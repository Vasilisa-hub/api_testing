import requests
from assertpy2 import assert_that

base_url = "https://httpbin.org/get"

def test_user_params():

    response = requests.get(base_url, params = {"search": "python"})
    assert_that(response.status_code).is_equal_to(200)
    body = response.json()
    assert_that(body["args"]["search"]).is_equal_to("python")



import requests
from assertpy2 import assert_that


base_url = "https://api.github.com"

response = requests.get(f"{base_url/user}")
assert_that(response.status_code).is_equal_to(200)
assert_that(response.json()).is_equal_to({"id"})