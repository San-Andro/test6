import requests

BASE_URL = "https://dog.ceo/api"

def test_invalid_breed_returns_error(): # порода не существует
    resp = requests.get(f"{BASE_URL}/breed/unknowbreed/images")
    data = resp.json()
    assert data["status"] == "error"

def test_invalid_subbreed_returns_error(): # подпорода не существует
    resp = requests.get(f"{BASE_URL}/breed/pug/unknownsubbreed/images")
    data = resp.json()
    assert data["status"] == "error"

def test_empty_breed_name_returns_error(): # пустое название породы
    resp = requests.get(f"{BASE_URL}/breed//images")
    data = resp.json()
    assert data["status"] == "error"

def test_invalid_subbreed_combination(): # неправильная комбинация
    resp = requests.get(f"{BASE_URL}/breed/pug/golden/images")
    data = resp.json()
    assert data["status"] == "error"

def test_long_breed_name(): # длинное название
    breed = "b" * 100
    resp = requests.get(f"{BASE_URL}/breed/{breed}/images")
    data = resp.json()
    assert data["status"] == "error"