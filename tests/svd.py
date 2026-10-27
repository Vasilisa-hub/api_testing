import pytest
from assertpy2 import assert_that

@pytest.mark.parametrize("status_code", [400, 403, 404, 500])
def test_status_code_get(api_session, status_code):
    response = api_session.get(f"https://httpbin.org/status/{status_code}")
    assert_that(response.status_code).is_equal_to(status_code)
