import requests

def packageExists(package_name: str) -> bool:
    url = f"https://pypi.org/pypi/{package_name}/json"
    response = requests.get(url)
    return response.status_code == 200

# Examples
print(packageExists("requests"))  # True
print(packageExists("fake-pkg-xyz-123"))  # False