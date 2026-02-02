class Parser:
    """
    Minimal parser for dev: returns a SOQL-like string or a simple sentinel.
    The MockSalesforceConnector ignores the query, so this is sufficient for local runs.
    """
    def parse(self, text: str) -> str:
        # naive parse - in real app translate NLP -> SOQL
        return "MOCK_QUERY_FOR: " + (text or "")