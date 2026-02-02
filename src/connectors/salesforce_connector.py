class SalesforceConnector:
    def __init__(self, username, password, security_token, client_id, client_secret):
        self.username = username
        self.password = password
        self.security_token = security_token
        self.client_id = client_id
        self.client_secret = client_secret
        self.session = None
        self.instance_url = None

    def authenticate(self):
        # Logic to authenticate with Salesforce API
        pass

    def execute_query(self, query):
        # Logic to execute SOQL or SOSL query
        pass

    def fetch_order_statistics(self, last_quarters=6):
        # Logic to fetch order statistics for the last specified quarters
        pass

    def format_response(self, response):
        # Logic to format the response from Salesforce
        pass