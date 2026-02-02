import os
import json
from connectors.mock_salesforce_connector import MockSalesforceConnector
from connectors.mock_powerbi_connector import MockPowerBIConnector
from agents.data_agent import DataAgent
from agents.powerbi_agent import PowerBIAgent
from nlp.parser import Parser
from utils.formatter import Formatter

def main():
    """
    Runs the app in mock mode by default. Set USE_MOCK=false to attempt real connectors.
    """
    use_mock = os.getenv("USE_MOCK", "true").lower() in ("1", "true", "yes")

    if use_mock:
        sf_connector = MockSalesforceConnector()
        pbi_connector = MockPowerBIConnector()
    else:
        # if you have real connectors implement them and configure Config
        from config import Config
        from connectors.salesforce_connector import SalesforceConnector
        from connectors.powerbi_connector import PowerBIConnector
        config = Config()
        sf_connector = SalesforceConnector(config.salesforce_api_key, config.salesforce_instance_url)
        pbi_connector = PowerBIConnector(config.powerbi_api_key, config.powerbi_workspace_id)

    parser = Parser()
    formatter = Formatter()

    data_agent = DataAgent(sf_connector, parser, formatter)
    powerbi_agent = PowerBIAgent(pbi_connector)

    request_text = "Give me last six quarter order and invoice statistics"
    formatted = data_agent.get_order_statistics(request_text)

    # Print formatted data; then create Power BI artifacts (mock)
    print(json.dumps(formatted, indent=2, ensure_ascii=False))
    pbi_result = powerbi_agent.create_dashboard(formatted)
    print(json.dumps(pbi_result, indent=2))

if __name__ == "__main__":
    main()