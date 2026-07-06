from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from model import ShipmentModel
def create_shipment(db: Session, tracking_number: str):
    shipment = db.query(ShipmentModel).filter(ShipmentModel.tracking_number == tracking_number).first()
    if shipment:raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Mã vận đơn này đã được khởi tạo trước đó")
    new_shipment = ShipmentModel(tracking_number=tracking_number)
    db.add(new_shipment)
    db.commit()
    db.refresh(new_shipment)
    return {"message": "Tạo mã vận đơn thành công", "data": new_shipment}
def get_all_shipments(db: Session):
    shipments = db.query(ShipmentModel).all()
    return {"message": "Danh sách mã vận đơn", "data": shipments}