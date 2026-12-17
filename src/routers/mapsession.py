from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from fastapi_restful.cbv import cbv
from sqlalchemy.orm import Session
import database
import models
from auth import verify_api_key

router = APIRouter(prefix="/mapsessions", tags=["mapsessions"])

class MapsessionBase(BaseModel):
    start: str
    end: str
    status: str

class MapsessionResponse(MapsessionBase):
    id: int


@cbv(router)
class MapSessionAPI():
    db: Session = Depends(database.get_db)
    api_key: str = Depends(verify_api_key)
    @router.get("/", response_model=list[MapsessionResponse], status_code=200)
    def get_all_maps(self):
        return self.db.query(models.Mapsession).all()

    @router.get("/{id}", response_model=MapsessionResponse, status_code=200)
    def get_map_by_id(self, id: int):
        map = self.db.query(models.Mapsession).filter(models.Mapsession.id == id).first()
        if not map:
            raise HTTPException(status_code=404, detail="Map not found")
        return map

    @router.post("/", response_model=MapsessionResponse, status_code=201)
    def create_map(self, mapsession: MapsessionBase):
        new_mapsession = models.Mapsession(
            start=mapsession.start,
            end=mapsession.end,
            status=mapsession.status
        )
        self.db.add(new_mapsession)
        self.db.commit()
        self.db.refresh(new_mapsession)
        return new_mapsession

    @router.delete("/{id}", status_code=204)
    def delete_map(self, id: int):
        map = self.db.query(models.Mapsession).filter(models.Mapsession.id == id).first()
        if map:
            self.db.delete(map)
            self.db.commit()
        else:
            raise HTTPException(status_code=404, detail="Map not found")