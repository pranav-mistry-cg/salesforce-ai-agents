import unittest
from src.connectors.salesforce_connector import SalesforceConnector
from src.connectors.powerbi_connector import PowerBIConnector

class TestSalesforceConnector(unittest.TestCase):
    def setUp(self):
        self.connector = SalesforceConnector()

    def test_connection(self):
        self.assertTrue(self.connector.connect())

    def test_execute_soql_query(self):
        query = "SELECT Id, Name FROM Order WHERE CreatedDate = LAST_N_MONTHS:6"
        result = self.connector.execute_soql(query)
        self.assertIsInstance(result, list)

class TestPowerBIConnector(unittest.TestCase):
    def setUp(self):
        self.connector = PowerBIConnector()

    def test_connection(self):
        self.assertTrue(self.connector.connect())

    def test_push_data(self):
        data = {"order_statistics": []}
        response = self.connector.push_data(data)
        self.assertEqual(response.status_code, 200)

if __name__ == '__main__':
    unittest.main()