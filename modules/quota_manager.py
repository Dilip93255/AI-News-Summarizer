import datetime as dt
import json, os

class QuotaManager:
    """A Blueprint for checking user's quota"""

    data_file = "data/quota.json"

    def __init__(self):

        # Make sure data dir exists before execution
        os.makedirs("data", exist_ok=True)

        if not os.path.exists(self.data_file):

            with open(self.data_file, 'w') as file:
                json.dump({"headlines_date": "", "topic_date": "", "topic_count": 0}, file, indent=4)


    def is_headlines_quota_limit_reached(self) -> bool:
        
        # typecast the object into a string
        today = str(dt.date.today())

        with open(self.data_file, 'r') as file:
            content = json.load(file)

        return content.get("headlines_date") == today
    

    def update_headlines_quota(self):
        today = str(dt.date.today())
        
        with open(self.data_file, 'r') as file:
            content = json.load(file)

        content["headlines_date"] = today

        with open(self.data_file, 'w') as file:
            json.dump(content, file, indent=4)
    

    def is_topic_quota_limit_reached(self) -> bool:

        today = str(dt.date.today())

        with open(self.data_file, 'r') as file:
            content = json.load(file)

        return content.get("topic_date") == today and content.get("topic_count") >= 10
    

    def update_topic_quota(self):
        today = str(dt.date.today())
        
        with open(self.data_file, 'r') as file:
            content = json.load(file)

        if content.get("topic_date") != today:
            content["topic_date"] = today
            content["topic_count"] = 1
        else:
            content["topic_count"] += 1

        with open(self.data_file, 'w') as file:
            json.dump(content, file, indent=4)