import requests
import json

class PhilipsTV:
    def __init__(self, ip, port=1925):
        self.url = f"http://{ip}:{port}/1/input/key"

    def send_key(self, key):
        payload = {"key": key}
        try:
            response = requests.post(self.url, data=json.dumps(payload), timeout=1)
            return response.status_code == 200
        except:
            return False