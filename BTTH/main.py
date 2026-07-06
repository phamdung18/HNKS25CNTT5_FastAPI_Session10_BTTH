from fastapi import FastAPI, Depends, status
from sqlalchemy.orm import Session
from database import engine, Base, get_db
from schema import ShipmentCreate
from use_service import create_shipment, get_all_shipments
Base.metadata.create_all(bind=engine)
app = FastAPI()
@app.post("/shipments", status_code=status.HTTP_201_CREATED)
def add_shipment(
    shipment: ShipmentCreate,
    db: Session = Depends(get_db)):
    return create_shipment(db, shipment.tracking_number)
@app.get("/shipments", status_code=status.HTTP_200_OK)
def get_shipments(db: Session = Depends(get_db)):
    return get_all_shipments(db)