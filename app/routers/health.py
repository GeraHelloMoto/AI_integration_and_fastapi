from fastapi import APIRouter


router = APIRouter()

@router.get("/health", summary="Проверка работоспособности")
async def health_check():
	return {"status": "ok"}