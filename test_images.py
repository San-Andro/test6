import requests
import re

BASE_URL = "https://dog.ceo/api"
URL_REGEX = re.compile(r"^https?://.*\.(jpg|jpeg|png)$")

def test_random_image_url(): # юрл пород рандом
    resp = requests.get(f"{BASE_URL}/breeds/image/random")
    url = resp.json()["message"]
    assert URL_REGEX.match(url)

def test_specific_breed_image_url(): # юрл мопсов рандом
    resp = requests.get(f"{BASE_URL}/breed/pug/images/random")
    url = resp.json()["message"]
    assert URL_REGEX.match(url)

def test_subbreed_image_url(): # юрл подпород рандом
    resp = requests.get(f"{BASE_URL}/breed/retriever/golden/images/random")
    url = resp.json()["message"]
    assert URL_REGEX.match(url)

def test_multiple_random_images_urls(): # юрл 5 картинок рандом
    resp = requests.get(f"{BASE_URL}/breeds/image/random/5")
    urls = resp.json()["message"]
    for url in urls:
        assert URL_REGEX.match(url)

def test_breed_images_urls(): # юрл 5 картинок мопсов
    resp = requests.get(f"{BASE_URL}/breed/pug/images")
    urls = resp.json()["message"]
    for url in urls[:5]:
        assert URL_REGEX.match(url)