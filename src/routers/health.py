from fastapi import APIRouter, Depends, HTTPException
from fastapi_restful.cbv import cbv

router = APIRouter(prefix="/health", tags=["health"])

@cbv(router)
class HealthAPI():
    @router.get("/", status_code=200)
    def health_check(self):
        return {"status": "healthy"}  # TODO: Implement