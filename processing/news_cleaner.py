def get_mock_news():
    # Replace later with real API
    return [
        "US inflation rises more than expected",
        "Federal Reserve signals possible rate hikes",
        "Geopolitical tensions increase in Middle East"
    ]

def format_news(news_list):
    return "\n".join(news_list[:3])