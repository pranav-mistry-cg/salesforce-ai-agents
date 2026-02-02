# Configuration settings for Salesforce and Power BI

import os

class Config:
    SALESFORCE_API_URL = os.getenv('SALESFORCE_API_URL', 'https://your_salesforce_instance.salesforce.com/services/data/vXX.0/')
    SALESFORCE_CLIENT_ID = os.getenv('SALESFORCE_CLIENT_ID', 'your_salesforce_client_id')
    SALESFORCE_CLIENT_SECRET = os.getenv('SALESFORCE_CLIENT_SECRET', 'your_salesforce_client_secret')
    SALESFORCE_USERNAME = os.getenv('SALESFORCE_USERNAME', 'your_salesforce_username')
    SALESFORCE_PASSWORD = os.getenv('SALESFORCE_PASSWORD', 'your_salesforce_password')
    SALESFORCE_SECURITY_TOKEN = os.getenv('SALESFORCE_SECURITY_TOKEN', 'your_salesforce_security_token')

    POWERBI_API_URL = os.getenv('POWERBI_API_URL', 'https://api.powerbi.com/v1.0/myorg/')
    POWERBI_CLIENT_ID = os.getenv('POWERBI_CLIENT_ID', 'your_powerbi_client_id')
    POWERBI_CLIENT_SECRET = os.getenv('POWERBI_CLIENT_SECRET', 'your_powerbi_client_secret')
    POWERBI_TENANT_ID = os.getenv('POWERBI_TENANT_ID', 'your_powerbi_tenant_id')