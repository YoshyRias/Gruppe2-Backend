from urllib import robotparser

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from fastapi_restful.cbv import cbv
from sqlalchemy.orm import Session
import database
import models

router = APIRouter(prefix="/roboter", tags=["roboter"])

class RobotBase(BaseModel):
    name: str
    model: str
    status: str

class RobotResponse(RobotBase):
    id: int


@cbv(router)
class RobotAPI():
    db: Session = Depends(database.get_db)
    @router.get("/", response_model=list[RobotResponse], status_code=200)
    def get_all_robots(self):
        return self.db.query(models.Roboter).all()

    @router.get("/{id}", response_model=RobotResponse, status_code=200)
    def get_robot_by_id(self, id: int):
        robot = self.db.query(models.Roboter).filter(models.Roboter.id == id).first()
        if not robot:
            raise HTTPException(status_code=404, detail="Robot not found")
        return robot

    @router.post("/", response_model=RobotResponse, status_code=201)
    def create_robot(self, robot: RobotBase):
        new_robot = models.Roboter(
            name=robot.name,
            model=robot.model,
            status=robot.status
        )
        self.db.add(new_robot)
        self.db.commit()
        self.db.refresh(new_robot)
        return new_robot

    @router.delete("/{id}", status_code=204)
    def delete_robot(self, id: int):
        new_robot = self.db.query(models.Robot).filter(models.Robot.id == id).first()
        if new_robot:
            self.db.delete(new_robot)
            self.db.commit()
        else:
            raise HTTPException(status_code=404, detail="Robot not found")