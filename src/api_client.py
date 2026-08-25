import requests


BASE_URL = "https://anapioficeandfire.com/api"


def get_all_data(endpoint):
    """
    Fetch all records from a paginated API endpoint.

    Args:
        endpoint (str): API endpoint such as 'books'.

    Returns:
        list: All records returned by the API.
    """

    all_data = []
    page = 1
    page_size = 50

    while True:
        url = f"{BASE_URL}/{endpoint}"

        params = {
            "page": page,
            "pageSize": page_size
        }

        try:
            response = requests.get(
                url,
                params=params,
                timeout=10
            )

            response.raise_for_status()

            data = response.json()

        except requests.exceptions.RequestException as error:
            print(f"API request failed: {error}")
            return []

        if not data:
            break

        all_data.extend(data)

        page += 1

    return all_data