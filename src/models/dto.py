from pydantic import BaseModel
from typing import List, Optional

class OrderStatisticsDTO(BaseModel):
    order_id: str
    order_date: str
    total_amount: float
    customer_id: str
    status: str

class InvoiceStatisticsDTO(BaseModel):
    invoice_id: str
    invoice_date: str
    total_amount: float
    order_id: str
    status: str

class AnalyticsResponseDTO(BaseModel):
    order_statistics: List[OrderStatisticsDTO]
    invoice_statistics: List[InvoiceStatisticsDTO]
    total_orders: int
    total_invoices: int
    total_revenue: float
    total_invoiced: float

class QueryResponseDTO(BaseModel):
    success: bool
    message: Optional[str] = None
    data: Optional[AnalyticsResponseDTO] = None