class MockPowerBIConnector:
    def __init__(self):
        pass

    def create_dataset(self, dataset_name, rows):
        # In real code push to Power BI REST API. Here we just return a fake id.
        print(f"[MockPowerBIConnector] create_dataset called: {dataset_name} rows={len(rows)}")
        return {"datasetId": "mock-ds-123"}

    def create_report(self, dataset_id, report_name):
        print(f"[MockPowerBIConnector] create_report called: {report_name} for dataset {dataset_id}")
        return {"reportId": "mock-report-123"}