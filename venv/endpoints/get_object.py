import requests
from endpoints.base_enpoint import Endpoint

class GetObject(Endpoint):

    def get_by_id(self, object_id):
        self.responce = requests.get(f'https://api.restful-api.dev/objects/{object_id}')
        self.responce = self.responce.json()

    def check_responce_id(self, object_id):
        assert self.response_json['id'] == object_id

    def check_responce_is_404(self):
        assert self.responce.status_code == 404