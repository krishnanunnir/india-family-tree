"""Self-tests for Kerala SIR-2002 Karthika decoder, parser, and household search."""
import unittest
from parse_roll import d, encode
from parse_sir2002 import ml, parse_middle, record
from search_roll import matches


class Tests(unittest.TestCase):
    def test_decode(self):
        for word in ['ശ്രീലത', 'പ്രേമചന്ദ്രൻ', 'സൈനബ', 'കൌസല്യ', 'രാമചന്ദ്രൻ']:
            self.assertEqual(d(encode(word)), word)

    def test_hyphen_drop(self):
        self.assertEqual(ml(encode('മാധ') + '-' + encode('വൻ')), 'മാധവൻ')

    def test_search_and_epic_stripped(self):
        row = record(
            '001', '002', '3', '4', '5',
            encode('അനിത പി രവി') + ' ABC0000000',
            '6', 'F', '30', encode('പാലക്കൽ'),
        )
        self.assertNotIn('ABC0000000', str(row))
        self.assertTrue(matches(row, dict(name=['ലത', 'അനിത'], relative=['രവി'], house=['പാലക്കൽ'])))
        self.assertFalse(matches(row, dict(name=['അനിത'], relative=['ലത'])))

    def test_ambiguous_relation_preserved(self):
        self.assertEqual(parse_middle(encode('അനിത പി പി രവി'))[2], '')


if __name__ == '__main__':
    unittest.main()
