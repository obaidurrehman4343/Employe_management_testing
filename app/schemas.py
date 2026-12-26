from pydantic import BaseModel, Field, ConfigDict


class EmployeeCreate(BaseModel):

    name: str = Field(min_length=2)

    email: str = Field(min_length=5)

    age: int = Field(ge=18, le=65)

    department: str = Field(min_length=2)


class EmployeeUpdate(BaseModel):

    name: str | None = Field(default=None, min_length=2)

    email: str | None = Field(default=None, min_length=5)

    age: int | None = Field(default=None, ge=18, le=65)

    department: str | None = Field(default=None, min_length=2)


class EmployeeResponse(BaseModel):

    id: int
    name: str
    email: str
    age: int
    department: str

    model_config = ConfigDict(from_attributes=True)