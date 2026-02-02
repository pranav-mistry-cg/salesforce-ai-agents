from pydantic import BaseModel
from typing import List, Optional

class OrderStatisticsQuery(BaseModel):
    start_date: str
    end_date: str
    fields: List[str] = ["Id", "Amount", "Status", "CreatedDate"]
    filters: Optional[dict] = None

class InvoiceStatisticsQuery(BaseModel):
    start_date: str
    end_date: str
    fields: List[str] = ["Id", "TotalAmount", "Status", "InvoiceDate"]
    filters: Optional[dict] = None

class QueryModel(BaseModel):
    order_statistics: OrderStatisticsQuery
    invoice_statistics: InvoiceStatisticsQuery

    def to_soql(self) -> str:
        # Convert the order statistics query to SOQL
        soql_query = f"SELECT {', '.join(self.order_statistics.fields)} FROM Order WHERE CreatedDate >= {self.order_statistics.start_date} AND CreatedDate <= {self.order_statistics.end_date}"
        if self.order_statistics.filters:
            soql_query += " AND " + " AND ".join([f"{k} = '{v}'" for k, v in self.order_statistics.filters.items()])
        return soql_query

    def to_sosl(self) -> str:
        # Convert the invoice statistics query to SOSL
        sosl_query = f"FIND {{*}} IN ALL FIELDS RETURNING Invoice {{ {', '.join(self.invoice_statistics.fields)} }} WHERE InvoiceDate >= {self.invoice_statistics.start_date} AND InvoiceDate <= {self.invoice_statistics.end_date}"
        return sosl_query