import pytest
import requests

from playwright_framework.config import config
from playwright_framework.utils.api_payloads import build_user_payload


@pytest.mark.api
def test_list_users() -> None:
    response = requests.get(f"{config.API_BASE_URL}/users", params={"page": 2}, timeout=10)

    assert response.status_code == 200
    assert response.json()["page"] == 2


@pytest.mark.api
def test_get_single_user() -> None:
    response = requests.get(f"{config.API_BASE_URL}/users/2", timeout=10)

    assert response.status_code == 200
    assert response.json()["data"]["id"] == 2


@pytest.mark.api
def test_create_user() -> None:
    payload = build_user_payload()
    response = requests.post(
        f"{config.API_BASE_URL}/users",
        json={"name": payload.name, "job": payload.job},
        timeout=10,
    )

    assert response.status_code == 201
    assert response.json()["name"] == payload.name


@pytest.mark.api
def test_update_user() -> None:
    payload = build_user_payload()
    response = requests.put(
        f"{config.API_BASE_URL}/users/2",
        json={"name": payload.name, "job": "Lead QA"},
        timeout=10,
    )

    assert response.status_code == 200
    assert response.json()["job"] == "Lead QA"


@pytest.mark.api
def test_delete_user() -> None:
    response = requests.delete(f"{config.API_BASE_URL}/users/2", timeout=10)

    assert response.status_code == 204
