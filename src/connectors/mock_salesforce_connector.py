import json
import os

class MockSalesforceConnector:
    def __init__(self, mock_filename="orders_invoices_last_6_quarters.json"):
        base = os.path.dirname(__file__)
        self.mock_path = os.path.abspath(os.path.join(base, "..", "mock_data", mock_filename))

    def execute_query(self, soql_query):
        # Ignores SOQL and returns the full mock dataset.
        try:
            with open(self.mock_path, "r", encoding="utf-8") as f:
                data = json.load(f)
            return data
        except FileNotFoundError:
            return []