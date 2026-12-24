import requests
from endpoints.base_enpoint import Endpoint

class DeleteObject(Endpoint):

    def delete_by_id(self, object_id):
        self.responce = requests.delete(f'https://api.restful-api.dev/objects/{object_id}')
        self.response_json = self.responce.json()