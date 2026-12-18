import requests
from gpt_consts import URL, DEFAULT_CONNECT_TIMEOUT, DEFAULT_READ_TIMEOUT, GET_READ_TIMEOUT, POST, GET



def get_tasks(api_key: str, url: str, timeout: tuple[float, float] = (DEFAULT_CONNECT_TIMEOUT, GET_READ_TIMEOUT)):
    headers = {"Authorization": f"Bearer {api_key}"}

    return request(GET, f"{url}/api/tasks", timeout, headers=headers)


def get_task(api_key: str, id: str, url: str, timeout: tuple[float, float] = (DEFAULT_CONNECT_TIMEOUT, GET_READ_TIMEOUT)):
    headers = {"Authorization": f"Bearer {api_key}"}

    return request(GET, f"{url}/api/tasks/{id}/results", timeout, headers=headers)


def connect(api_key: str, url: str, timeout: tuple[float, float] = (DEFAULT_CONNECT_TIMEOUT, DEFAULT_READ_TIMEOUT)):
    headers = {"Authorization": f"Bearer {api_key}"}

    return request(POST, f"{url}/api/connect", timeout, headers=headers)


def request(method, url, timeout, **kwargs):
    try:
        return requests.request(method, url, timeout=timeout, **kwargs)
    except requests.exceptions.ConnectTimeout:
        raise Exception(f"Could not connect to EmailGPT within {timeout[0]:g} seconds.")
    except requests.exceptions.ReadTimeout:
        raise Exception(f"EmailGPT did not respond within {timeout[1]:g} seconds.")
    except requests.exceptions.ConnectionError as e:
        raise Exception(f"Connection error with EmailGPT: {e}")