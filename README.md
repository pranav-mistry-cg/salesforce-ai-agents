# Salesforce AI Agents

This project implements a set of AI agents designed to interact with Salesforce and Power BI for retrieving and reporting order statistics from an e-commerce application.

## Project Structure

```
salesforce-ai-agents
├── src
│   ├── agents
│   │   ├── data_agent.py        # Responsible for processing natural language input and retrieving order statistics from Salesforce.
│   │   ├── powerbi_agent.py      # Communicates with Power BI API to create dashboards and push formatted data.
│   │   └── __init__.py           # Initializes the agents module.
│   ├── connectors
│   │   ├── salesforce_connector.py # Handles connection to Salesforce API and executes queries.
│   │   ├── powerbi_connector.py    # Manages connection to Power BI API for data submission.
│   │   └── __init__.py             # Initializes the connectors module.
│   ├── nlp
│   │   ├── parser.py               # Processes input string and extracts information for queries.
│   │   └── __init__.py             # Initializes the NLP module.
│   ├── models
│   │   ├── query_models.py         # Defines data models for SOQL and SOSL queries.
│   │   └── dto.py                  # Contains Data Transfer Objects for order statistics.
│   ├── utils
│   │   └── formatter.py            # Utility functions for formatting data for Power BI.
│   ├── main.py                     # Main entry point for the application.
│   └── config.py                   # Configuration settings for API keys and endpoints.
├── tests
│   ├── test_data_agent.py          # Unit tests for the DataAgent class.
│   └── test_connectors.py          # Unit tests for the connector classes.
├── pyproject.toml                  # Configuration file specifying dependencies and build settings.
├── requirements.txt                # Lists required Python packages.
├── .env.example                    # Example of environment variables needed for configuration.
└── README.md                       # Documentation for the project.
```

## Installation

1. Clone the repository:
   ```
   git clone https://github.com/yourusername/salesforce-ai-agents.git
   cd salesforce-ai-agents
   ```

2. Install the required packages:
   ```
   pip install -r requirements.txt
   ```

3. Set up environment variables by copying `.env.example` to `.env` and filling in the necessary API keys and configurations.

## Usage

To run the application, execute the following command:
```
python src/main.py
```

## Future Enhancements

- Additional AI agents can be implemented to extend functionality.
- Integration with an AI chatbot for natural language processing and interaction.

## Contributing

Contributions are welcome! Please open an issue or submit a pull request for any enhancements or bug fixes.