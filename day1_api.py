import json
from urllib.request import urlopen
from urllib.error import HTTPError, URLError

url = "https://restcountries.com/v3.1/name/kenya"

try:
    with urlopen(url) as response:
        data = json.loads(response.read().decode("utf-8"))

    country = data[0]

    name = country["name"]["common"]
    capital = country["capital"][0]
    population = country["population"]
    currency = list(country["currencies"].keys())[0]

    print(f"Country: {name}")
    print(f"Capital: {capital}")
    print(f"Population: {population:,}")
    print(f"Currency: {currency}")
except HTTPError as error:
    print("Request failed. Status:", error.code)
except URLError as error:
    print("Request failed:", error.reason)