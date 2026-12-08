import json
class ConfigLoader:
    @staticmethod
    def load_config(env='qa'):
        with open(f"config/{env}.json") as file:
            return json.load(file)