from utilities.api_assertions import ApiAssertions
import pytest

@pytest.mark.skip(reason='Public demo credentials invalid')
def test_login_success(auth_service):
    
    response = auth_service.login()

    print("STATUS:", response.status)
    print("HEADERS:", response.headers)
    print("BODY:", response.text())
    ApiAssertions.verify_status_code(response,200)

'''def test_login_without_password(
        auth_service):

    response = auth_service.login(
        "eve.holt@reqres.in",
        ""
    )

    ApiAssertions.verify_status_code(
        response,
        400
    )
    '''