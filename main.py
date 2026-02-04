import requests
from datetime import datetime, timezone

class HelperAgent():
    def __init__(self, token, surveys):
        self.token = token
        self.surveys = surveys
    def get_timestamp(self):
        return datetime.now(timezone.utc).isoformat(timespec='milliseconds').replace('+00:00', 'Z')
    def getOpportunities(self):
        data = {
            "api": {
                    "version": "3.28",
                    "command": "opportunities-list",
            },
            "session": {
                "clientIdentifier": "HHWeb/1.0 Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36 web",
                "clientTimestamp": self.get_timestamp(),
                "clientTZOffset": 360,
                "authcode": self.token
            }
        }
        req = requests.post("https://api.helperhelper.com/3.0/service.php", json=data).json()['opportunities']
        return req
    def getDetails(self, id):
        data = {
            "api": {
                    "version": "3.28",
                    "command": "opportunity-detail",
            },
            "opportunityid": str(id),
            "session": {
                "clientIdentifier": "HHWeb/1.0 Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36 web",
                "clientTimestamp": self.get_timestamp(),
                "clientTZOffset": 360,
                "authcode": self.token
            }
        }
        req = requests.post("https://api.helperhelper.com/3.0/service.php", json=data).json()
        return req
    def joinOpportunity(self, details):
        timeslots = details['timeslots'][0]
        data = {
            "api": {
                "version": "3.28",
                "command": "commitment-add"
            },
            "commitment": {
                "duration": timeslots['duration'],
                "message": "",
                "privacy": 0, 
                "start": timeslots['start'],
                "surveys": self.surveys,
                "timeslotid": details['timeslots'][0]['id'],
            },
            "session": {
                "clientIdentifier": "HHWeb/1.0 Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36 web",
                "clientTimestamp": self.get_timestamp(),
                "clientTZOffset": 360,
                "authcode": self.token
            }
        }
        req = requests.post("https://api.helperhelper.com/3.0/service.php", json=data).json()
        return req