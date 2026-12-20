import requests, json

# Base URL      : https://generativelanguage.googleapis.com/v1beta/
# Endpoint Path : models/gemini-2.5-flash:generateContent
GEMINI_ENDPOINT_URL = "https://generativelanguage.googleapis.com/v1beta/models/gemini-3.5-flash-lite:generateContent"

class NewsSummarizer:
    """A blueprint for summarizing given news data through an API request"""

    def __init__(self, api_key:str):
        self.api_key = api_key

    
    def summarize(self, data:list):

        prompt_text = "You are an intelligent assistant, read these news articles and summarize the key mentioned points in a clear and shortened way.\n"
        prompt_text += "Please answer in plain text only (no markdown formatting). Provide the summary without unnecessary confirmation messages.\n"
        prompt_text += "You can use dashes, numbered lines. use uppercase letters to output a comprehensive title before each article then skip a line and begin the summary.\n"
        prompt_text += "Any non-english news article must be translated into english\n\n"

        for index, article in enumerate(data, start=1):
            author = article.get("author", "Unknown")
            title = article.get("title", "Untitled")
            description = article.get("description", "Empty")
            content = article.get("content", "No content")

            prompt_text += f"Article Number: {index}:\n"
            prompt_text += f"Author: {author}\n"
            prompt_text += f"Title: {title}\n"
            prompt_text += f"Description: {description}\n"
            prompt_text += f"Content: {content}\n"
            prompt_text += "-" * 30 + "\n"


        headers = {
            "Content-Type": "application/json",
            "x-goog-api-key": self.api_key
        }

        payload = {
            "contents": [
                {
                    "parts": [
                        {"text": prompt_text}
                    ]
                }
            ]
        }

        try:
            response = requests.post(url=GEMINI_ENDPOINT_URL, headers=headers, data=json.dumps(payload))

            if response.status_code == 200:
                retrieved_data = response.json()
                answer = retrieved_data.get("candidates")[0].get("content").get("parts")[0].get("text")
                return f"\n\n{answer}\n"
            
            else:

                if response.status_code in [400, 401, 403]:
                    return None
                else:
                    return f"[ERROR]: {response.status_code} {response.reason}.\n"
            
        except requests.exceptions.ConnectionError:
            return "[ERROR]: No internet connection! Please check your Wi-Fi.\n"
        
        except requests.exceptions.ConnectTimeout:
            return "[ERROR]: The server took too long to respond.\n"