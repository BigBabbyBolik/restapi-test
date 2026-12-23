import requests

def create_object():
  payload = {
    "name": "Apple MacBook Pro 16",
    "data": {
      "year": 2019,
      "price": 1849.99,
      "CPU model": "Intel Core i9",
      "Hard disk size": "1 TB"
    }
  }
  response = requests.post('https://api.restful-api.dev/objects', json=payload).json()
  print(response)


def get_object():
  responce = requests.get('https://api.restful-api.dev/objects/ff808181a2289a8e01a2a23ca9426ae8').json()
  print(responce)

def chechge_object():
  payload = {
      "name": "Apple MacBook Pro 20",
      "data": {
        "year": 2021,
        "price": 1849.99,
        "CPU model": "M1",
        "Hard disk size": "1 TB"
      }
    }
  responce = requests.put('https://api.restful-api.dev/objects/ff808181a2289a8e01a2a23ca9426ae8', json=payload).json()
  print(responce)

def delete_object():
  responce = requests.delete('https://api.restful-api.dev/objects/ff808181a2289a8e01a2a23ca9426ae8').json()
  print(responce)