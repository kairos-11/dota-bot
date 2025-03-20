import requests


class ProxyTooManyRequestsError(Exception):
    pass


class Proxy:
    def __init__(self, config, logger):
        self.__config = config
        self.__logger = logger

    def check_proxy(self, proxy):
        try:
            response = requests.get(
                "https://httpbin.org/ip",
                proxies={
                    "http": proxy,
                    "https": proxy,
                },
                timeout=5,
            )
            if response.status_code == 200:
                self.__logger.success(f"Proxy {proxy} is working")
                return True
        except Exception:
            self.__logger.info(f"Proxy {proxy} is not working")
            return False
        return False

    def get_with_proxy(self, url, proxy):
        response = requests.get(
            url,
            proxies={
                "http": proxy,
                "https": proxy,
            },
            timeout=5,
        )
        if response.status_code == 429:
            raise ProxyTooManyRequestsError("Request returns with 429 error")
        return response
