import requests

BASE_URL = "https://dog.ceo/api"

def test_get_all_breeds_success(): # список всех пород
    resp = requests.get(f"{BASE_URL}/breeds/list/all")
    assert resp.status_code == 200
    data = resp.json()
    assert data["status"] == "success"

def test_breeds_list_no_empty(): # список не пустой
    resp = requests.get(f"{BASE_URL}/breeds/list/all")
    breeds = resp.json()["message"]
    assert len(breeds) > 0

def test_breeds_sorted(): # сортировка
    resp = requests.get(f"{BASE_URL}/breeds/list/all")
    breeds = resp.json()["message"]
    breed_names = list(breeds.keys())
    sorted_breed_names = sorted(breed_names)
    assert breed_names == sorted_breed_names

def test_breed_sub_breeds(): # поиск подпород
    resp = requests.get(f"{BASE_URL}/breeds/list/all")
    breeds_data = resp.json()["message"]
    assert "poodle" in breeds_data
    assert len(breeds_data["poodle"]) > 0

def test_breed_names_unique(): # уникальность
    resp = requests.get(f"{BASE_URL}/breeds/list/all")
    breeds = resp.json()["message"]
    breed_names = list(breeds.keys())
    unique_breed_names = set(breed_names)
    assert len(breed_names) == len(unique_breed_names)