import hashlib
import hmac
import logging
import time
from urllib.parse import urlencode

import requests

logger = logging.getLogger("trading_bot.client")

BASE_URL = "https://testnet.binancefuture.com"


class BinanceClient:
    def __init__(self, api_key: str, api_secret: str):
        self.api_key = api_key
        self.api_secret = api_secret
        self.session = requests.Session()
        self.session.headers.update({"X-MBX-APIKEY": self.api_key})

    def _sign(self, params: dict) -> dict:
        params["timestamp"] = int(time.time() * 1000)
        params["recvWindow"] = 5000
        query_string = urlencode(params)
        signature = hmac.new(
            self.api_secret.encode("utf-8"),
            query_string.encode("utf-8"),
            hashlib.sha256,
        ).hexdigest()
        params["signature"] = signature
        return params

    def place_order(self, params: dict) -> dict:
        url = f"{BASE_URL}/fapi/v1/order"
        signed = self._sign(params.copy())

        loggable = {k: v for k, v in signed.items() if k not in ("signature", "timestamp", "recvWindow")}
        logger.info("REQUEST  POST /fapi/v1/order | %s", loggable)

        try:
            resp = self.session.post(url, data=signed, timeout=10)
            data = resp.json()
            if not resp.ok:
                logger.error("API ERROR  status=%d | %s", resp.status_code, data)
                raise RuntimeError(
                    f"Binance API error {resp.status_code}: {data.get('msg', data)}"
                )
            logger.info("RESPONSE  %s", data)
            return data

        except requests.exceptions.ConnectionError as exc:
            logger.error("NETWORK ERROR: %s", exc)
            raise
        except requests.exceptions.Timeout:
            logger.error("REQUEST TIMEOUT")
            raise RuntimeError("Request timed out. Check your network.")
