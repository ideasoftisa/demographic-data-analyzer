import unittest
from demographic_data_analyzer import calculate_demographic_data

class DemographicDataAnalyzerTests(unittest.TestCase):
    def test_output_structure(self):
        result = calculate_demographic_data(print_data=False)
        self.assertIsInstance(result, dict)
        self.assertIn('race_count', result)
        self.assertIn('average_age_men', result)
        self.assertIn('percentage_bachelors', result)

if __name__ == '__main__':
    unittest.main()