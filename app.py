from modules import news_fetcher, news_summarizer, quota_manager
import sys


class NewsCLI:
    """A blueprint for running and managing program logic"""

    def __init__(self, news_api:str, gemini_api:str):
        self.news_api = news_api
        self.gemini_api = gemini_api
        self.news_fetcher = news_fetcher.NewsFetcher(self.news_api)
        self.news_summarizer = news_summarizer.NewsSummarizer(self.gemini_api)
        self.quota = quota_manager.QuotaManager()

    
    @staticmethod
    def menu():
        print("""[1]: NEWS HEADLINES\n[2]: NEWS ABOUT TOPIC\n[3]: EXIT\n""")


    @staticmethod
    def option():
        while True:
            try:
                user_option = input("What would you like to do? : ")
                if user_option not in ['1', '2', '3']:
                    print("[WARN]: Invalid input.\n")
                else:
                    return user_option
            except KeyboardInterrupt:
                print("\nProgram interrupted by user.\n")
                sys.exit()


    @staticmethod
    def exit_program():
        print("[OK]: Program ended successfully.\n")
        sys.exit()


    def news_headlines(self):

        country_codes = {
            "uk": 'gb',
            "usa": 'us',
            "russia": 'ru',
            "france": 'fr'
        }
        available_categories = ("Business", "Sports", "Health", "Economics", "Tech")

        while True:
            if self.quota.is_headlines_quota_limit_reached():
                print("\n[INFO]: You have reached your daily limit.\n")
                return
            
            print("[INFO]: Current available countries: ")
            for key, value in country_codes.items():
                print(f"{key:<7}: {value}")

            country_choice = input("\nChoose a country: ").lower()

            # condition handles case of entering country name
            if country_choice in country_codes.keys():
                # convert to country code to pass it into the API request
                country_choice = country_codes.get(country_choice)

            # condition handles case of entering country code
            elif country_choice in country_codes.values():
                pass

            else:
                print("[WARN]: Unavailable country.\n")
                continue

            while True:
                print("[INFO]: Current available categories: ")
                print(*available_categories, sep=" - ")

                category_choice = input("\nChoose a category: ")
                if category_choice.title() in available_categories:
                    articles_list = self.news_fetcher.get_news_by_headlines(country_choice, category_choice)

                    if articles_list:
                        result = self.news_summarizer.summarize(articles_list)

                        if result is None:
                            print("\n[ERROR]: Invalid Gemini API Key!\n")
                            input("Enter anything to continue ... ")
                            sys.exit()

                        else:
                            print(result)
                            self.quota.update_headlines_quota()
                            return
                    
                    elif articles_list is None:
                        print("\n[ERROR]: Invalid NewsAPI Key!\n")
                        input("Enter anything to continue ... ")
                        sys.exit()

                    elif articles_list == []:
                        print("[INFO]: No results.\n")
                        return
                    
                    else:
                        return
                    
                else:
                    print("[WARN]: Unavailable category.\n")


    def news_topic(self):
        while True:
            if self.quota.is_topic_quota_limit_reached():
                print("\n[INFO]: You have reached your daily limit.\n")
                return
            
            try:
                topic = input("Choose any topic you'd like: ")
                if not topic:
                    print("[ERROR]: You did not enter anything.\n")
                else:
                    articles_list = self.news_fetcher.get_news_topic(topic)

                    if articles_list:
                        result = self.news_summarizer.summarize(articles_list)
                        
                        if result is None:
                            print("\n[ERROR]: Invalid Gemini API Key!\n")
                            input("Enter anything to continue ... ")
                            sys.exit()

                        else:
                            print(result)
                            self.quota.update_topic_quota()
                            return
                    
                    elif articles_list == []:
                        print("[INFO]: No results.\n")
                        return
                    
                    elif articles_list is None:
                        print("\n[ERROR]: Invalid NewsAPI Key!\n")
                        input("Enter anything to continue ... ")
                        sys.exit()
                    
                    else:
                        return

            except KeyboardInterrupt:
                print("\nProgram interrupted by user.\n")
                sys.exit()


    def run(self):
        """Method contains a loop to run the application"""

        print(f"""
            {"╔════════════════════════╗":>50}
            {"║   AI NEWS SUMMARIZER   ║":>50}
            {"╚════════════════════════╝":>50}       
        """)

        while True:
            self.menu()
            choice = self.option()

            match choice:
                case '1': self.news_headlines()
                case '2': self.news_topic()
                case '3': self.exit_program()