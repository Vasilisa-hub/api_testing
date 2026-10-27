import pytest
import requests
from assertpy2 import assert_that

base_url1 = "https://httpbin.org/status/404"
base_url2 =  "https://httpbin.org/status/500"


def test_status_codes():
    response = requests.get(f"{base_url1}")
    assert_that(response.status_code).is_equal_to(404)

    response = requests.get(f"{base_url2}")
    assert_that(response.status_code).is_equal_to(500)


