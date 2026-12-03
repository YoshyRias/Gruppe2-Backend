from sqlite3 import Blob
from fastapi import APIRouter
from pydantic import BaseModel
from fastapi_restful.cbv import cbv
from sqlalchemy import DateTime

router = APIRouter(prefix="/maps", tags=["maps"])

# Pydentic Schemas
class MapBase(BaseModel):
    sourceId: int
    name: str
    createdAt: DateTime
    frame: str
    cellSize: int
    width: int
    height: int
    originX: int
    originY: int
    originYaw: int
    rasterDate: Blob


class MapResponse(MapBase):
    id: int


@cbv(router)
class MapAPI():
    @router.get("/", response_model=list[MapResponse], status_code=200)
    def get_all_maps(self):
        # Implementation for fetching all maps
        pass

    @router.get("/{id}", response_model=MapResponse, status_code=200)
    def get_map_by_id(self, id: int):
        # Implementation for fetching a map by ID
        pass

    @router.post("/", response_model=MapResponse, status_code=201)
    def create_map(self, map: MapBase):
        # Implementation for creating a new map
        pass

    @router.put("/{id}", response_model=MapResponse, status_code=200)
    def update_map(self, id: int, map: MapBase):
        # Implementation for updating an existing map
        pass

    @router.delete("/{id}", status_code=204)
    def delete_map(self, id: int):
        # Implementation for deleting a map
        pass
