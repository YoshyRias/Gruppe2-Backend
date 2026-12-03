from sqlalchemy import Column, Integer, String, Double, ForeignKey
from sqlalchemy.types import BLOB
from database import Base


class Roboter(Base):
    __tablename__ = "roboter"

    id = Column(Integer, primary_key=True)
    name = Column(String, index=True)
    modell = Column(String, index=True)
    createdAt = Column(String, index=True)

class Mapsession(Base):
    __tablename__ = "mapsession"

    id = Column(Integer, primary_key=True)
    roboterId = Column(Integer, ForeignKey("roboter.id"))
    start = Column(String, index=True)
    end = Column(String, index=True)
    status = Column(String, index=True)

class Map(Base):
    __tablename__ = "map"

    id = Column(Integer, primary_key=True)
    sessionId = Column(Integer, ForeignKey("mapsession.id"))
    name = Column(String, index=True)
    frame = Column(String, index=True)
    source = Column(String, index=True)
    createdAt = Column(String, index=True)
    cellSize = Column(Double, index=True)
    width = Column(Integer, index=True)
    height = Column(Integer, index=True)
    originX = Column(Double, index=True)
    originY = Column(Double, index=True)
    originYaw = Column(Double, index=True)
    rasterData = Column(BLOB, index=True)