# pyrefly: ignore [missing-import]
from pydantic import BaseModel, Field, ValidationError, field_validator


class ApiRequestPayload(BaseModel):
    request_id: str
    endpoint: str
    retry_count: int = Field(default=0, ge=0, le=5) 
    headers: dict[str, str] = Field(default_factory=dict)

    @field_validator("endpoint")
    @classmethod
    def must_start_with_slash(cls, value: str) -> str:
        if not value.startswith("/"):
            raise ValueError("endpoint must start with '/'")
        return value
  
    
# 1. Valid payload test (coerces "3" to 3):
raw_data = {
    "request_id": "req-1",
    "endpoint": "/api/v1/users",
    "retry_count": "3",
}
payload = ApiRequestPayload.model_validate(raw_data)
print("Validated JSON:")
print(payload.model_dump_json(indent=2))

# 2. Invalid payload test (caught by Pydantic):
try:
    ApiRequestPayload.model_validate({
        "request_id": "req-2",
        "endpoint": "api/v1/users",  # Missing leading slash
        "retry_count": 10,           # Exceeds max 5
    })
except ValidationError as e:
    print("\nValidation Errors Caught:")
    print(e.errors())