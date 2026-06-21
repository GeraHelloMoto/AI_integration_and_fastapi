from pydantic import BaseModel, EmailStr, Field, field_validator
import re 


class ContactRequest(BaseModel):
	name: str = Field(..., min_length=2, max_length=100, examples=["John Smith"])
	phone: str = Field(..., examples=["+79604043746"])
	email: EmailStr = Field(..., examples=["user@example.com"])
	comment: str = Field(..., min_length=10, max_length=2000, examples=["Kitten pics"])

	@field_validator("phone")
	@classmethod
	def validate_phone(cls, v: str) -> str:
		pattern = r"^\+?[\d\s\-\(\)]{7,15}$"
		if not re.match(pattern, v):
			raise ValueError("Некорректный формат телефона")
		return v 


class ContactResponse(BaseModel):
	message: str 
	sentiment: str | None = None
	category: str | None = None 

class ErrorResponse(BaseModel):
	detail: str 