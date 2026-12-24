import requests
from endpoints.base_enpoint import Endpoint

class UpdateObject(Endpoint):


    def update_by_id(self, oject_id, payload):
        self.responce = responce = requests.put(
            f'https://api.restful-api.dev/objects/{obj_id}',json=payload)
        self.response_json = self.responce.json()

    def check_responce_name(self, name):
        assert self.responce_json['name'] == name