
from app.database import SessionLocal
from app import models

db=SessionLocal()

b1=models.Building(address="Moscow Lenin 1",latitude=55.75,longitude=37.61)
b2=models.Building(address="Moscow Tverskaya 5",latitude=55.76,longitude=37.60)
b3=models.Building(address="Moscow Arbat 10",latitude=55.74,longitude=37.59)

food=models.Activity(name="Food")
meat=models.Activity(name="Meat",parent_id=1)
milk=models.Activity(name="Milk",parent_id=1)
cars=models.Activity(name="Cars")
parts=models.Activity(name="Parts",parent_id=4)

org1=models.Organization(name="Roga i Kopyta",building=b1)
org2=models.Organization(name="Milk Factory",building=b2)
org3=models.Organization(name="Auto Parts Shop",building=b3)

org1.activities=[food]
org2.activities=[milk]
org3.activities=[parts]

db.add_all([b1,b2,b3,food,meat,milk,cars,parts,org1,org2,org3])
db.commit()

print("Seed data inserted")
