import json

class ApiLogger:
    @staticmethod
    def log(response):
        print("\n status:",response.status)
        try:
            print(
                json.dumps(response.json(),indent=4)
            )
        except:
            print(response.text())            