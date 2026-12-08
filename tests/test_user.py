from faker import Faker

def test_get_single_user(user_service):
    user_id = 2
    response = user_service.get_user(user_id)
    assert response.status == 200
    body=response.json()
    assert body["id"] == user_id

def test_validate_user_details(
        user_service):

    response = user_service.get_user(2)

    body = response.json()

    body = response.json()

    assert body["id"] == 2
    assert body["email"]
    assert body["firstName"]
    assert body["lastName"]
    
def test_get_user_list(
        user_service):

    response = user_service.get_users()

    assert response.status == 200

    body = response.json()

    assert len(body["users"]) > 0 
    
fake=Faker()           

'''def test_create_user(user_service):
    payload = {
        "name": fake.name(),
        "job": fake.job()
    }

    response = user_service.create_user(payload)

    assert response.status == 201

    body = response.json()

    assert body["name"] == payload["name"]

    assert body["job"] == payload["job"]'''