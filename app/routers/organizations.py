
from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from ..database import get_db
from .. import models
from ..utils import haversine, collect_activity_ids

router = APIRouter(prefix="/organizations", tags=["organizations"])

@router.get("/{org_id}")
def get_org(org_id:int, db:Session=Depends(get_db)):
    return db.query(models.Organization).filter(models.Organization.id==org_id).first()

@router.get("/search/name")
def search_name(query:str, db:Session=Depends(get_db)):
    return db.query(models.Organization).filter(models.Organization.name.ilike(f"%{query}%")).all()

@router.get("/by-building/{building_id}")
def by_building(building_id:int, db:Session=Depends(get_db)):
    return db.query(models.Organization).filter(models.Organization.building_id==building_id).all()

@router.get("/by-activity/{activity_id}")
def by_activity(activity_id:int, db:Session=Depends(get_db)):
    activity=db.query(models.Activity).get(activity_id)
    ids=[]
    collect_activity_ids(activity,ids)
    return db.query(models.Organization).join(models.organization_activity)        .filter(models.organization_activity.c.activity_id.in_(ids)).all()

@router.get("/near")
def near(lat:float, lon:float, radius_km:float=Query(1), db:Session=Depends(get_db)):
    result=[]
    orgs=db.query(models.Organization).all()
    for o in orgs:
        b=o.building
        if b:
            d=haversine(lat,lon,b.latitude,b.longitude)
            if d<=radius_km:
                result.append(o)
    return result

@router.get("/box")
def bounding_box(min_lat:float,max_lat:float,min_lon:float,max_lon:float, db:Session=Depends(get_db)):
    buildings=db.query(models.Building).filter(
        models.Building.latitude>=min_lat,
        models.Building.latitude<=max_lat,
        models.Building.longitude>=min_lon,
        models.Building.longitude<=max_lon
    ).all()
    result=[]
    for b in buildings:
        result+=b.organizations if hasattr(b,"organizations") else []
    return result
