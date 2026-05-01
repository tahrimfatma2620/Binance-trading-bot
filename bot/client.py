import hashlib
import hmac
import time
import os
import requests
from urllib.parse import urlencode
from dotenv import load_dotenv
from bot.logging_config import setup_logger

load_dotenv()
logger = setup_logger(__name__)

BASE_URL = os.getenv("BINANCE_BASE_URL", "https://demo-fapi.binance.com")
API_KEY = os.getenv("BINANCE_API_KEY")
SECRET_KEY = os.getenv("BINANCE_SECRET_KEY")

def _sign(params: dict) -> str:
    query = urlencode(params)
    signature = hmac.new(
        SECRET_KEY.encode("utf-8"),
        query.encode("utf-8"),
        hashlib.sha256
    ).hexdigest()
    return signature


def get_headers() -> dict:
    return {"X-MBX-APIKEY": API_KEY}


def post_order(params: dict) -> dict:
    params["timestamp"] = int(time.time() * 1000)
    params["signature"] = _sign(params)

    url = f"{BASE_URL}/fapi/v1/order"
    logger.debug(f"POST {url} | params={params}")

    try:
        response = requests.post(url, headers=get_headers(), params=params, timeout=10)
        data = response.json()
        logger.debug(f"Response status={response.status_code} | body={data}")

        if response.status_code != 200:
            logger.error(f"API error | code={data.get('code')} msg={data.get('msg')}")
            raise ValueError(f"API Error {data.get('code')}: {data.get('msg')}")

        return data

    except requests.exceptions.ConnectionError:
        logger.error("Network failure - could not reach Binance API")
        raise
    except requests.exceptions.Timeout:
        logger.error("Request timed out")
        raise


