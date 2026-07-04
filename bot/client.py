"""
Binance Futures REST API Client
Author: Vignesh
"""

from __future__ import annotations

import hashlib
import hmac
import logging
import os
from typing import Any
from urllib.parse import urlencode

import requests
from dotenv import load_dotenv

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")
logger = logging.getLogger("trading_bot")


class BinanceAPIError(Exception):
    """Raised when Binance returns an API error."""


class BinanceFuturesClient:

    def __init__(self) -> None:

        self.api_key = os.getenv("BINANCE_TESTNET_API_KEY")
        self.api_secret = os.getenv("BINANCE_TESTNET_API_SECRET")
        self.base_url = os.getenv(
            "BINANCE_TESTNET_BASE_URL",
            "https://demo-fapi.binance.com",
        )

        if not self.api_key:
            raise ValueError("Missing BINANCE_TESTNET_API_KEY")

        if not self.api_secret:
            raise ValueError("Missing BINANCE_TESTNET_API_SECRET")

        self.session = requests.Session()

        self.session.headers.update(
            {
                "X-MBX-APIKEY": self.api_key,
                "Content-Type": "application/x-www-form-urlencoded",
            }
        )

        logger.info("Binance Futures REST client initialized.")

    # ------------------------------------------------------------

    def get_server_time(self) -> int:

        response = self.session.get(
            f"{self.base_url}/fapi/v1/time",
            timeout=10,
        )

        response.raise_for_status()

        return response.json()["serverTime"]

    # ------------------------------------------------------------

    def _generate_signature(self, params: dict[str, Any]) -> str:

        query = urlencode(params)

        return hmac.new(
            self.api_secret.encode(),
            query.encode(),
            hashlib.sha256,
        ).hexdigest()

    # ------------------------------------------------------------

    def signed_request(
        self,
        method: str,
        endpoint: str,
        params: dict[str, Any],
    ) -> dict:

        params["timestamp"] = self.get_server_time()

        params["recvWindow"] = 5000

        params["signature"] = self._generate_signature(params)

        url = self.base_url + endpoint

        logger.info("%s %s", method, url)
        logger.info("PARAMS -> %s", params)

        response = self.session.request(
            method=method,
            url=url,
            params=params,
            timeout=15,
        )

        logger.info("STATUS -> %s", response.status_code)

        if not response.ok:

            logger.error(response.text)

            raise BinanceAPIError(response.text)

        return response.json()

    # ------------------------------------------------------------

    def ping(self) -> bool:

        response = self.session.get(
            f"{self.base_url}/fapi/v1/ping",
            timeout=5,
        )

        return response.status_code == 200