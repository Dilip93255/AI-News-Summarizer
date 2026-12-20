import os, sys
from dotenv import load_dotenv
from app import NewsCLI

if __name__ == '__main__':

    load_dotenv()

    news_api_key = os.getenv("NEWS_API_KEY")
    gemini_api_key = os.getenv("GEMINI_API_KEY")

    if not news_api_key:
        print("[ERROR]: NEWS API KEY WAS NOT FOUND!")
        input("\nEnter anything to continue... ")
        sys.exit()

    if not gemini_api_key:
        print("[ERROR]: GEMINI API KEY WAS NOT FOUND!")
        input("\nEnter anything to continue... ")
        sys.exit()

    application = NewsCLI(news_api_key, gemini_api_key)
    application.run()