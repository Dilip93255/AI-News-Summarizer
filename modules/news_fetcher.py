import requests

# base url for getting news articles by headlines (country + category)
NEWS_HEADLINES_URL = "https://newsapi.org/v2/top-headlines"

# base url for getting all news articles about one specific topic
NEWS_TOPIC_URL = "https://newsapi.org/v2/everything"

class NewsFetcher:
    """A blueprint responsible for fetching news through an API request"""

    def __init__(self, api_key:str):
        """Initializes the attributes of a created object"""
        self.api_key = api_key


    def get_news_by_headlines(self, country_code:str, category:str):
        """
        This instance method makes an API request and returns data based on
        the country and category entered.
        """
        parameters = {
            "country": country_code,
            "category": category,
            "apiKey": self.api_key
        }

        try:
            # [EXPLANATION]: `params` PARAMETER
            # `params` parameter injects the the key-value pairs of a given dictionary into the given url
            # each value is assigned to a key using `=`
            # each key-value pair in the url is separated by `&`
            # `params` also injects a `?` sign before the first key-value pair
            #  params parameter also automatically encodes spaces and special characters (like transforming a space to %20)

            response = requests.get(params=parameters, url=NEWS_HEADLINES_URL, timeout=5)
            if response.status_code == 200:
                news_package = response.json()
                # get only 10 articles
                news_articles = news_package.get("articles")[:10]
                
                if not news_articles:
                    return []
                
                else:
                    return news_articles
                
            else:

                if response.status_code in [400, 401, 403]:
                    return None
                
                else:
                    print(f"[ERROR]: Server responded with status code: {response.status_code}.\n")
                    return False
                
        except requests.exceptions.ConnectionError:
            print("[ERROR]: No internet connection! Please check your Wi-Fi.\n")
            return
        except requests.exceptions.ConnectTimeout:
            print("[ERROR]: The server took too long to respond.\n")
            return


    def get_news_topic(self, topic:str):
        """
        This instance method makes an API request and returns data based on
        the topic entered.
        """
        parameters = {
            "q": topic,
            "sortBy": "publishedAt",
            "apiKey": self.api_key
        }

        try:
            response = requests.get(params=parameters, url=NEWS_TOPIC_URL, timeout=5)
            if response.status_code == 200:
                news_package = response.json()
                # get only 10 articles
                news_articles = news_package.get("articles")[:10]

                if not news_articles:
                    return []
                
                else:
                    return news_articles
                
            else:

                if response.status_code in [400, 401, 403]:
                    return None
                
                else:
                    print(f"[ERROR]: Server responded with status code: {response.status_code}.\n")
                    return False
                
        except requests.exceptions.ConnectionError:
            print("[ERROR]: No internet connection! Please check your Wi-Fi.\n")
            return
        except requests.exceptions.ConnectTimeout:
            print("[ERROR]: The server took too long to respond.\n")
            return