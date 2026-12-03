from sqlite3 import Blob
from pydantic import BaseModel
from sqlalchemy import Column, Integer, String, DateTime


class Source(BaseModel):
    __tablename__ = "source"

    id: Column(Integer, primary_key=True)
    description: Column(String, index=True)


class Map(BaseModel):
    __tablename__ = "map"

    id: Column(Integer, primary_key=True)
    sourceId: Column(Integer, index=True, foreign_key="source.id")
    name: Column(String, index=True)
    createdAt: Column(DateTime, index=True)
    frame: Column(String, index=True)
    cellSize: Column(Integer, index=True)
    width: Column(Integer, index=True)
    height: Column(Integer, index=True)
    originX: Column(Integer, index=True)
    originY: Column(Integer, index=True)
    originYaw: Column(Integer, index=True)
    rasterDate: Column(Blob, index=True)