"""
Tools Module - Contains all tools used by the unified assistant
"""

import yfinance as yf
from crewai.tools import tool
from dotenv import load_dotenv
import os

load_dotenv()

# Lazy initialization of web search tool
_web_search_tool = None

def get_web_search_tool():
    """Lazy load web search tool only when needed"""
    global _web_search_tool
    if _web_search_tool is None:
        from crewai_tools import SerperDevTool
        _web_search_tool = SerperDevTool()
    return _web_search_tool


@tool("Live Stock Information Retriever")
def get_stock_price(stock_symbol: str) -> str:
    """
    Retrieves the latest stock price and market data for a given stock symbol.

    Parameters:
        stock_symbol (str): The ticker symbol (e.g., AAPL, TSLA, MSFT)

    Returns:
        str: Comprehensive stock information
    """
    try:
        stock = yf.Ticker(stock_symbol)
        info = stock.info

        current_price = info.get("regularMarketPrice") or info.get("currentPrice")
        change = info.get("regularMarketChange")
        change_percent = info.get("regularMarketChangePercent")
        volume = info.get("volume")
        market_cap = info.get("marketCap")
        currency = info.get("currency", "USD")
        company_name = info.get("longName", stock_symbol.upper())

        if current_price is None:
            return f"Could not fetch price for {stock_symbol}. Please check the symbol."

        volume_str = f"{volume:,} shares" if volume else "N/A"
        market_cap_str = f"{market_cap:,} {currency}" if market_cap else "N/A"
        change_str = f"{change:.2f}" if change else "N/A"
        change_pct_str = f"{round(change_percent, 2)}%" if change_percent else "N/A"

        result = f"""
Stock Analysis for {company_name} ({stock_symbol.upper()}):
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
📊 Current Price: {current_price} {currency}
📈 Daily Change:  {change_str} ({change_pct_str})
📦 Volume:        {volume_str}
💰 Market Cap:    {market_cap_str}
        """
        return result
    except Exception as e:
        return f"Error fetching stock data: {str(e)}"

@tool("Historical Stock Data Retriever")
def get_historical_stock_data(stock_symbol: str, period: str = "1mo") -> str:
    """
    Retrieves historical stock price data for research and visualization.
    
    Parameters:
        stock_symbol (str): The ticker symbol (e.g., AAPL).
        period (str): The time period (e.g., 1mo, 3mo, 6mo, 1y).
        
    Returns:
        str: Historical price data summary.
    """
    try:
        import pandas as pd
        stock = yf.Ticker(stock_symbol)
        hist = stock.history(period=period)
        if hist.empty:
            return f"No historical data found for {stock_symbol}."
        
        # Select last 5 days for a summary
        recent = hist.tail(5)
        summary = recent[['Close', 'Volume']].to_string()
        return f"Recent historical data for {stock_symbol}:\n{summary}"
    except Exception as e:
        return f"Error fetching historical data: {str(e)}"


@tool("Sentiment Analysis Tool")
def analyze_sentiment(text: str) -> str:
    """
    Analyzes the sentiment (positive, neutral, negative) of a given text or news snippet.
    """
    # Simple rule-based sentiment for speed, or could be replaced with LLM call
    positive_words = ['breakthrough', 'gain', 'growth', 'innovation', 'success', 'rise', 'positive', 'win']
    negative_words = ['decline', 'loss', 'fail', 'drop', 'risk', 'negative', 'cut', 'warning']
    
    text_lower = text.lower()
    pos_count = sum(1 for word in positive_words if word in text_lower)
    neg_count = sum(1 for word in negative_words if word in text_lower)
    
    if pos_count > neg_count:
        return "Positive"
    elif neg_count > pos_count:
        return "Negative"
    else:
        return "Neutral"
