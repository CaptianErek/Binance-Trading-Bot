import logging
from binance.client import Client
from binance.exceptions import BinanceAPIException,BinanceRequestException

logger = logging.getLogger(__name__)

class BinanceFuturesClient:
    def __init__(self, api_key: str, api_secret_key: str):
        self.client = Client(api_key, api_secret_key, testnet=True)
        # Override to Futures Testnet URL (library default testnet points to spot testnet)
        self.client.FUTURES_URL = Client.FUTURES_TESTNET_URL
        logger.info(f"Binance futures client initialized | Futures URL: {self.client.FUTURES_URL}")

    def place_order(self,**params):
        try:
            logger.info(f"Sending Orders : {params}")
            response = self.client.futures_create_order(**params)
            logger.info(f"Order Response : {response}")
            return response
        except BinanceAPIException as e:
            logger.error(f"Binance API Exception : {e}")
            raise
        except BinanceRequestException as e:
            logger.error(f"Binance Request Exception : {e}")
            raise
        except Exception as e:
            logger.error(f"Exception : {e}")
            raise

        