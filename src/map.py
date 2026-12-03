import sqlalchemy
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from fastapi_restful.cbv import cbv
from sqlalchemy.orm import Session
import database
import models

router = APIRouter(prefix="/maps", tags=["maps"])

class MapBase(BaseModel):
    name: str
    createdAt: str
    source: str
    frame: str
    cellSize: float
    width: int
    height: int
    originX: float
    originY: float
    originYaw: float
    rasterData: bytes

class MapResponse(MapBase):
    id: int


@cbv(router)
class MapAPI():
    db: Session = Depends(database.get_db)
    @router.get("/", response_model=list[MapResponse], status_code=200)
    def get_all_maps(self):
        return self.db.query(models.Map).all()

    @router.get("/{id}", response_model=MapResponse, status_code=200)
    def get_map_by_id(self, id: int):
        map = self.db.query(models.Map).filter(models.Map.id == id).first()
        if not map:
            raise HTTPException(status_code=404, detail="Map not found")
        return map

    @router.post("/", response_model=MapResponse, status_code=201)
    def create_map(self, map: MapBase):
        new_map = models.Map(
            name=map.name,
            createdAt=map.createdAt,
            source=map.source,
            frame=map.frame,
            cellSize=map.cellSize,
            width=map.width,
            height=map.height,
            originX=map.originX,
            originY=map.originY,
            originYaw=map.originYaw,
            rasterData=map.rasterData
        )
        self.db.add(new_map)
        self.db.commit()
        self.db.refresh(new_map)
        return new_map

    @router.delete("/{id}", status_code=204)
    def delete_map(self, id: int):
        map = self.db.query(models.Map).filter(models.Map.id == id).first()
        if map:
            self.db.delete(map)
            self.db.commit()
        else:
            raise HTTPException(status_code=404, detail="Map not found")


healthrouter = APIRouter(prefix="/health", tags=["health"])

@cbv(healthrouter)
class HealthAPI():
    @healthrouter.get("/", status_code=200)
    def health_check(self):
        return {"status": "healthy"} #TODO: Implement