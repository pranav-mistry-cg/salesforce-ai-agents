class DataAgent:
    def __init__(self, salesforce_connector, nlp_parser, formatter):
        self.salesforce_connector = salesforce_connector
        self.nlp_parser = nlp_parser
        self.formatter = formatter

    def process_request(self, request_text):
        query = self.nlp_parser.parse(request_text)
        data = self.salesforce_connector.execute_query(query)
        formatted_data = self.formatter.format_data(data)
        return formatted_data

    def get_order_statistics(self, request_text):
        return self.process_request(request_text)