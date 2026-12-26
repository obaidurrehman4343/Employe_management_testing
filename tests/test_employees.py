# TEST 1: CREATE EMPLOYEE

def test_create_employee(client):

    response = client.post(
        "/employees",
        json={
            "name": "Obaid",
            "email": "obaid@example.com",
            "age": 30,
            "department": "IT"
        }
    )

    assert response.status_code == 201
    assert response.json()["name"] == "Obaid"


# TEST 2: GET ALL EMPLOYEES

def test_get_employees(client):

    client.post(
        "/employees",
        json={
            "name": "Ali",
            "email": "ali@example.com",
            "age": 25,
            "department": "HR"
        }
    )

    response = client.get("/employees")

    assert response.status_code == 200
    assert len(response.json()) == 1


# TEST 3: GET SINGLE EMPLOYEE

def test_get_single_employee(client):

    create = client.post(
        "/employees",
        json={
            "name": "Ahmed",
            "email": "ahmed@example.com",
            "age": 28,
            "department": "IT"
        }
    )

    employee_id = create.json()["id"]

    response = client.get(f"/employees/{employee_id}")

    assert response.status_code == 200
    assert response.json()["name"] == "Ahmed"


# TEST 4: UPDATE EMPLOYEE

def test_update_employee(client):

    create = client.post(
        "/employees",
        json={
            "name": "Ali",
            "email": "ali@example.com",
            "age": 25,
            "department": "HR"
        }
    )

    employee_id = create.json()["id"]

    response = client.patch(
        f"/employees/{employee_id}",
        json={"department": "IT"}
    )

    assert response.status_code == 200
    assert response.json()["department"] == "IT"


# TEST 5: DELETE EMPLOYEE

def test_delete_employee(client):

    create = client.post(
        "/employees",
        json={
            "name": "Usman",
            "email": "usman@example.com",
            "age": 32,
            "department": "Finance"
        }
    )

    employee_id = create.json()["id"]

    response = client.delete(f"/employees/{employee_id}")

    assert response.status_code == 204

    check = client.get(f"/employees/{employee_id}")

    assert check.status_code == 404


# TEST 6: DUPLICATE EMAIL

def test_duplicate_email(client):

    employee = {
        "name": "Ali",
        "email": "ali@example.com",
        "age": 25,
        "department": "HR"
    }

    client.post("/employees", json=employee)

    response = client.post("/employees", json=employee)

    assert response.status_code == 409


# TEST 7: INVALID AGE

def test_invalid_age(client):

    response = client.post(
        "/employees",
        json={
            "name": "Ali",
            "email": "ali@example.com",
            "age": 15,
            "department": "HR"
        }
    )

    assert response.status_code == 422


# TEST 8: EMPLOYEE NOT FOUND

def test_employee_not_found(client):

    response = client.get("/employees/999")

    assert response.status_code == 404