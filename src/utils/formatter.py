class Formatter:
    """
    Minimal formatter for dev: returns raw data unchanged or a simple transformed dict
    suitable for Power BI ingestion.
    """
    def format_data(self, data):
        # pass-through for now; extend to aggregate by quarter or produce DataFrame
        return data