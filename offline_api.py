import requests

BASE_URL = "https://example.invalid"
TOKEN = "PLACEHOLDER_TOKEN"


def get_learner(learner_id):

    try:

        response = requests.get(
            f"{BASE_URL}/api/learner/{learner_id}",
            headers={
                "Authorization":
                f"Bearer {TOKEN}"
            },
            timeout=10
        )

        return response.status_code

    except requests.RequestException as e:
        print(e)


def post_learner(data):

    try:

        response = requests.post(
            f"{BASE_URL}/api/learner",
            json=data,
            timeout=10
        )

        return response.status_code

    except requests.RequestException as e:
        print(e)


def put_learner(learner_id, data):

    try:

        response = requests.put(
            f"{BASE_URL}/api/learner/{learner_id}",
            json=data,
            timeout=10
        )

        return response.status_code

    except requests.RequestException as e:
        print(e)


def delete_learner(learner_id):

    try:

        response = requests.delete(
            f"{BASE_URL}/api/learner/{learner_id}",
            timeout=10
        )

        return response.status_code

    except requests.RequestException as e:
        print(e)