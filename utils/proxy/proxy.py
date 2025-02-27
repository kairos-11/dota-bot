# The code below checks which proxies are working
import requests


def main():
    proxies = [...]

    def check_proxy(proxy):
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
                print(f"Proxy {proxy} is working")  # SHOULD BE LOGGED WITH LOGGER
                return True
        except Exception:
            print(f"Proxy {proxy} is not working")  # SHOULD BE LOGGED WITH LOGGER
            return False
        return False

    # Фильтруем рабочие прокси
    working_proxies = [proxy for proxy in proxies if check_proxy(proxy)]
    print(
        len(working_proxies),
        len(proxies),
        working_proxies,
    )


if __name__ == "__main__":
    main()
