from fastapi import FastAPI
from map import router
import database, models

models.Base.metadata.create_all(bind=database.engine)

app = FastAPI(title="myApp", description="myApp", version="1.0.0")


# include map router
app.include_router(router)

@app.get("/")
def root():
    return {"Message": "This is the lovely backend of the Roboter project."}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)