from core.config_loader import load_config
from core.llm_client import LLMClient
from processing.data_loader import get_gold_data, get_trend_summary
from processing.news_cleaner import get_mock_news, format_news
from inference.predictor import Predictor

def load_prompt():
    with open("prompts/sentiment_prompt.txt", "r") as f:
        return f.read()

def run_pipeline():
    # Load config
    config = load_config()

    # Init LLM
    llm = LLMClient(config)

    # Load data
    df = get_gold_data()
    trend = get_trend_summary(df)

    # Load news
    news_list = get_mock_news()
    news = format_news(news_list)

    # Load prompt
    prompt_template = load_prompt()

    # Predict
    predictor = Predictor(llm, prompt_template)
    result = predictor.predict(news, trend)

    return result