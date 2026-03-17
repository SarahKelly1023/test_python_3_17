
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..database import get_db
from .. import models

router=APIRouter(prefix="/buildings",tags=["buildings"])

@router.get("/")
def list_buildings(db:Session=Depends(get_db)):
    return db.query(models.Building).all()
