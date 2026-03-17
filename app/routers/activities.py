
from fastapi import APIRouter,Depends,HTTPException
from sqlalchemy.orm import Session
from ..database import get_db
from .. import models

router=APIRouter(prefix="/activities",tags=["activities"])

MAX_DEPTH=3

def get_depth(activity, db):
    depth=1
    while activity.parent_id:
        activity=db.query(models.Activity).get(activity.parent_id)
        depth+=1
        if depth>MAX_DEPTH:
            return depth
    return depth

@router.post("/")
def create_activity(name:str,parent_id:int|None=None, db:Session=Depends(get_db)):
    if parent_id:
        parent=db.query(models.Activity).get(parent_id)
        depth=get_depth(parent,db)
        if depth>=MAX_DEPTH:
            raise HTTPException(status_code=400,detail="Max depth 3 exceeded")
    act=models.Activity(name=name,parent_id=parent_id)
    db.add(act)
    db.commit()
    db.refresh(act)
    return act

@router.get("/")
def list_activities(db:Session=Depends(get_db)):
    return db.query(models.Activity).all()
