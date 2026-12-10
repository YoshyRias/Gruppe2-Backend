from fastapi import FastAPI
from routers import health, map, mapsession, roboter
import database, models

models.Base.metadata.create_all(bind=database.engine)

app = FastAPI(title="myApp", description="myApp", version="1.0.0")


app.include_router(health.router)
app.include_router(map.router)
app.include_router(mapsession.router)
app.include_router(roboter.router)

@app.get("/")
def root():
    return {"Message": "This is the lovely backend of the Roboter project."}

#TODO: Add authentication and authorization

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)