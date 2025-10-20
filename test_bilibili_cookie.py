import requests

url = "https://api.bilibili.com/x/web-interface/nav"

cookies = {
    "SESSDATA": "49204554%2C1772712017%2Cfef4b%2A92CjApn29T0sGlEg4i7WRnXj1RdfdWgC5DQbDpatSvTqmcuTkcIEUqcuvsif1jWZcjL1ASVmw2YVlka21aemRrQTZ0MXN4N1h4OFlfUS1RLWhNOWJtYUM0ODFnV3ZUTng2cWJteDFjdm9QSDYxTHBOeVdaMHQxSGlOS3lCYUE1NF9qaEF5TVgyenRBIIEC",
    "bili_jct": "8d0c655f3e535269238a6ff8a3fa5bdf",
    "DedeUserID": "18717671",
}

headers = {
    "User-Agent": "Mozilla/5.0",
    "Referer": "https://www.bilibili.com/"
}

resp = requests.get(url, cookies=cookies, headers=headers, timeout=10)
print(resp.json())
