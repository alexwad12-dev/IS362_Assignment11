

import pandas as pd
import requests

api_url = 'https://api.nytimes.com/svc/mostpopular/v2//shared/1/facebook.json?api-key=Juo8VW5Za4o9znKl9lOSb2UG6p5HdoLc'

def main():

    print(f"Fetching API data from {api_url}")

    try:
        response = requests.get(api_url)
        response.raise_for_status()
        data = response.json()

        articles_data = data.get("results", [])

        df = pd.DataFrame(articles_data)[["published_date", "title", "abstract"]]

        print(df)

    except requests.exceptions.HTTPError as http_err:
        print(f"HTTP error occurred: {http_err}")
    except requests.exceptions.RequestException as err:
        print(f"An error occurred while making the request: {err}")
    except KeyError:
        print("Error: 'results' key not found in the JSON response. Check API output.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


if __name__ == "__main__":
    main()