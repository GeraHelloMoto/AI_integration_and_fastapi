from fastapi import APIRouter, Request, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.database import get_db
from app.models.contact import ContactRequest, ContactResponse, ErrorResponse
from app.services.contact_service import ContactService
from app.middlewares.rate_limiter import rate_limiter

router = APIRouter()

@router.post(
    "/contact",
    response_model=ContactResponse,
    responses={
        400: {"model": ErrorResponse},
        429: {"model": ErrorResponse},
        500: {"model": ErrorResponse}
    }
)
async def submit_contact(
    request: Request,
    body: ContactRequest,
    db: AsyncSession = Depends(get_db)
):
    await rate_limiter.check(request)

    client_ip = request.client.host if request.client else "unknown"

    contact_service = ContactService(db)
    result = await contact_service.process_contact(body.model_dump(), client_ip)
    return result