
from fastapi import FastAPI
from app.schemas import EmployeeCreate, EmployeeUpdate, EmployeeResponse
from app.database import engine

app = FastAPI()

# Temporary employee storage
employees = []

# Generate employee IDs
next_id = 1


@app.get("/")
def home():
    return {"message": "Employee Management API"}


# Create employee
@app.post("/employees", response_model=EmployeeResponse)
def create_employee(employee: EmployeeCreate):

    global next_id

    new_employee = {
        "id": next_id,
        **employee.model_dump()
    }

    employees.append(new_employee)

    next_id += 1

    return new_employee


# Get all employees
@app.get("/employees", response_model=list[EmployeeResponse])
def get_employees():

    return employees


# Update employee
@app.patch("/employees/{employee_id}", response_model=EmployeeResponse)
def update_employee(employee_id: int, employee: EmployeeUpdate):

    for emp in employees:

        if emp["id"] == employee_id:

            update_data = employee.model_dump(exclude_unset=True)

            emp.update(update_data)

            return emp

    return {"message": "Employee not found"}

from sqlalchemy import text

@app.get("/test-db")
def test_db():
    with engine.connect() as connection:
        result = connection.execute(text("SELECT 1"))
        return {"database": "Connected successfully"}
