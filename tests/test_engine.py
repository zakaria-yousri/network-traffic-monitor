import json
import unittest
from pathlib import Path
from engine import review

class TestAnalysis(unittest.TestCase):
    def test_sample_has_timed_connection_records(self):
        data=json.loads((Path(__file__).parents[1]/'sample.json').read_text(encoding='utf-8'))
        columns, rows, summary=review(data)
        self.assertIn('Timestamp', columns)
        self.assertEqual(len(rows), len(data))
        self.assertGreater(sum(x['bytes'] for x in summary.values()), 0)

    def test_bad_size_and_timestamp_are_rejected(self):
        with self.assertRaises(ValueError): review([{'protocol':'TCP','bytes':-1}])
        with self.assertRaises(ValueError): review([{'protocol':'TCP','bytes':1,'timestamp':'tomorrow'}])

    def test_direction_and_byte_share_are_calculated(self):
        _, rows, summary=review([{'protocol':'tcp','bytes':75,'direction':'outbound'},{'protocol':'udp','bytes':25,'direction':'inbound'}])
        self.assertEqual(rows[0][4], 'Outbound')
        self.assertEqual(summary['TCP']['share'], 75.0)

if __name__ == '__main__': unittest.main()
