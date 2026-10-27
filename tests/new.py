import pytest
from assertpy2 import assert_that


@pytest.mark.parametrize("user_id", [1, 2, 3])
def test_get(api_session, base_url, user_id):
    response = api_session.get(f"{base_url}/users/{user_id}")

    assert_that(response.status_code).is_equal_to(200)
    body = response.json()
    assert_that(body["id"]).is_equal_to(user_id)

@pytest.mark.parametrize("status_code", [300, 400, 403, 404, 500])
def test_status_code_get(api_session, status_code):
    response = api_session.get(f"https://httpbin.org/status/{status_code}")
    assert_that(response.status_code).is_equal_to(status_code)
