import unittest
from src.agents.data_agent import DataAgent
from unittest.mock import patch

class TestDataAgent(unittest.TestCase):

    @patch('src.agents.data_agent.SalesforceConnector')
    @patch('src.agents.data_agent.NLPParser')
    def setUp(self, MockNLPParser, MockSalesforceConnector):
        self.nlp_parser = MockNLPParser.return_value
        self.salesforce_connector = MockSalesforceConnector.return_value
        self.data_agent = DataAgent(self.nlp_parser, self.salesforce_connector)

    def test_process_input_valid_query(self):
        self.nlp_parser.parse.return_value = "SELECT Id, Amount FROM Order WHERE CreatedDate = LAST_N_MONTHS:6"
        result = self.data_agent.process_input("Give me last six month order and invoice statistics")
        self.assertEqual(result, self.salesforce_connector.execute_query.return_value)

    def test_process_input_invalid_query(self):
        self.nlp_parser.parse.return_value = None
        with self.assertRaises(ValueError):
            self.data_agent.process_input("Invalid query")

    @patch('src.agents.data_agent.format_data')
    def test_format_data(self, mock_format_data):
        mock_format_data.return_value = {"formatted_data": "data"}
        data = [{"Id": 1, "Amount": 100}]
        result = self.data_agent.format_data(data)
        self.assertEqual(result, {"formatted_data": "data"})

if __name__ == '__main__':
    unittest.main()