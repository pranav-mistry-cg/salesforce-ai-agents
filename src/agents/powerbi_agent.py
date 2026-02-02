class PowerBIAgent:
    def __init__(self, powerbi_connector):
        # store connector instance so create_dashboard can use it
        self.connector = powerbi_connector

    def create_dashboard(self, rows, dataset_name="OrdersInvoicesStats", report_name="Orders Report"):
        ds = self.connector.create_dataset(dataset_name, rows)
        rpt = self.connector.create_report(ds.get("datasetId"), report_name)
        return {"dataset": ds, "report": rpt}

    def create_dashboard1(self, order_statistics):
        # Format the data for Power BI
        formatted_data = self.format_data_for_powerbi(order_statistics)
        # Push the data to Power BI
        self.powerbi_connector.push_data(formatted_data)
        # Create a new dashboard in Power BI
        self.powerbi_connector.create_dashboard(formatted_data)

    def format_data_for_powerbi(self, order_statistics):
        # Implement the logic to format order statistics for Power BI
        formatted_data = {
            "columns": ["Order ID", "Total Amount", "Date", "Status"],
            "data": []
        }
        for order in order_statistics:
            formatted_data["data"].append([
                order["id"],
                order["total_amount"],
                order["date"],
                order["status"]
            ])
        return formatted_data