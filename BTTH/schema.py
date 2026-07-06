from pydantic import BaseModel
class ShipmentCreate(BaseModel):
    tracking_number: str