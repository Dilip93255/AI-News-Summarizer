# 🤖 AI News Summarizer
A Python-based CLI program that fetches different types of news using NewsAPI, then passes them to Gemini API request to summarize them into a clear, short and informative summaries

![AI News Summarizer Demo](assets/demo.gif)

## ⭐ Features
1. **Search By Headlines** : This option is useful if you just want to quickly check top headlines. When selected, the user will be prompted to enter one of the available countries, then select a specific available category.

2. **Search By Topic** : This option fetches the latest news about a specific given topic. When selected, the user will only be asked to enter any topic they'd like.

3. **AI Summarization** : The fetched news requested are passed to Gemini API request in order to summarize the articles in a clean, shortened way.

4. **Quota Limitations** : When fetching the summarized news is successful, the program will immediately log today's date into a json file `quota.json`. This ensures the user does not exceed the limit of *Search By Headlines* which is one time per day, and the limit of *Search By Topic* which is ten times per day. These limitations are implemented to prevent users from exceeding API request limits as it is applied to `Search By Topic`, and to not fetch the same repetitive news as it is applied to `Search By Headlines`.

5. **Solid Defensive Programming** : The program handles any unexpected input from the user, and also handles empty lists and None values to prevent the program from crashing.

    Example:
    ```python
    if result is None:
        print("\n[ERROR]: Invalid Gemini API Key!\n")
        input("Enter anything to continue ... ")
        sys.exit()
    ```

    Gemini API request returns None if the API key is invalid, the program outputs an error message to warn the user, then quit the whole program so that the user can change/edit their API key.

## ⚙ Technologies
1. **Python** : The core engine (v3.13).
2. **OOP** : For code reusability and scalability.
3. **APIs** : To fetch NEWS and summarize them.
4. **JSON** : To track user usage.
5. **Modules** : *sys* - *os* - *requests* - *json* - *datetime*
    - `sys` : to use **exit** function to safely quit the program.
    - `os` : to check **data** folder and **quota.json** file existence.
    - `requests` : to deal with API requests and payloads.
    - `json` : to gracefully transform a dict into json and json into dict.
    - `datetime` : to get today's date and compare it to the registred date in **quota.json**.

## 📥 Installation and Setup
1. Clone the repository
```bash
git clone https://github.com/blazusta/ai-news-summarizer
cd ai-news-summarizer
```

2. Install requirements
```bash
pip install -r requirements.txt
```

3. Get API Setup
    - Get a free News API key from https://newsapi.org/
    - Get a free Gemini API key from https://aistudio.google.com/api-keys
    - Rename `example.env` to `.env`
    - Put your API keys in `.env` and save

4. Run The Program
```bash
python main.py
```

## 📁 Project Structure
```
AI_News_Summarizer/
├── .gitignore
├── app.py
├── example.env
├── main.py
├── README.md
├── requirements.txt
│
├── modules/
│   ├── __init__.py
│   ├── news_fetcher.py
│   ├── news_summarizer.py
│   └── quota_manager.py
│
├── assets/
│   └── demo.gif
│
└── data
    └── quota.json
```