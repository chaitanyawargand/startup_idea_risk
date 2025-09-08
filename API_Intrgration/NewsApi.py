from serpapi import GoogleSearch

SERPAPI_KEY = "1f6735fda452091f065301cc969e8936475f60799d41bc694767b1f5f898c0dd"

def startup_news(query):
    try:
        params = {
            "engine": "google_news",
            "q": query,
            "api_key": SERPAPI_KEY,
            "num": 10
        }
        search = GoogleSearch(params)
        results = search.get_dict()
        articles = results.get("news_results", [])

        if not articles:
            return "No relevant startup news found."

        clean_results = []
        for article in articles:
            title = article.get("title", "No Title")
            source = article.get("source", {}).get("name") or article.get("source")
            clean_results.append(f"- {title} ({source})")

        return "\n".join(clean_results)
    except Exception as e:
        return f"Error fetching news: {e}"
if __name__ == "__main__":
    startup_idea = input("Enter your startup idea: ")
    print("\nFetching startup news...\n")
    news = startup_news(startup_idea)
    print("=Startup News=")
    print(news)
