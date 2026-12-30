from pydantic import BaseModel, EmailStr, Field


# Schema for creating an employee
class EmployeeCreate(BaseModel):

    name: str = Field(min_length=2, max_length=50)

    email: EmailStr

    age: int = Field(gt=18)

    department: str

    salary: float = Field(gt=0)


# Schema for updating an employee
class EmployeeUpdate(BaseModel):

    name: str | None = Field(default=None, min_length=2, max_length=50)

    email: EmailStr | None = None

    age: int | None = Field(default=None, gt=18)

    department: str | None = None

    salary: float | None = Field(default=None, gt=0)


# Schema for returning employee information
class EmployeeResponse(BaseModel):

    id: int

    name: str

    email: EmailStr

    age: int

    department: str

    salary: float