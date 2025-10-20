import requests
import subprocess
import time
import os

ROOM_ID = "1099348"
cookies = {
    "SESSDATA": "49204554%2C1772712017%2Cfef4b%2A92CjApn29T0sGlEg4i7WRnXj1RdfdWgC5DQbDpatSvTqmcuTkcIEUqcuvsif1jWZcjL1ASVmw2YVlka21aemRrQTZ0MXN4N1h4OFlfUS1RLWhNOWJtYUM0ODFnV3ZUTng2cWJteDFjdm9QSDYxTHBOeVdaMHQxSGlOS3lCYUE1NF9qaEF5TVgyenRBIIEC",
    "bili_jct": "8d0c655f3e535269238a6ff8a3fa5bdf",
    "DedeUserID": "18717671",
}
UA = "Mozilla/5.0"
OUTPUT_DIR = "downloads/Bilibili/星一/"

headers = {
    "User-Agent": UA,
    "Referer": f"https://live.bilibili.com/{ROOM_ID}",
}

def is_living(room_id):
    """检测是否开播"""
    url = f"https://api.live.bilibili.com/room/v1/Room/get_info?room_id={room_id}"
    try:
        resp = requests.get(url, cookies=cookies, headers=headers, timeout=10).json()
        return resp["data"]["live_status"] == 1
    except Exception as e:
        print("检测直播状态失败:", e)
        return False

def get_flv_url(room_id):
    """通过新接口获取直播流 URL"""
    url = (
        "https://api.live.bilibili.com/xlive/web-room/v2/index/getRoomPlayInfo"
        f"?room_id={room_id}&protocol=0,1&format=0,1,2&codec=0,1&qn=10000&platform=web&ptype=8"
    )
    resp = requests.get(url, cookies=cookies, headers=headers, timeout=10).json()
    if resp["code"] == 0:
        try:
            streams = resp["data"]["playurl_info"]["playurl"]["stream"]
            for s in streams:
                for f in s["format"]:
                    for c in f["codec"]:
                        url_info = c["url_info"][0]
                        return url_info["host"] + c["base_url"] + url_info["extra"]
        except Exception as e:
            print("解析直播流失败:", e)
    return None

def record():
    """循环检测 + 录制"""
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    while True:
        if not is_living(ROOM_ID):
            print("主播未开播，180秒后再检测...")
            time.sleep(180)
            continue

        flv_url = get_flv_url(ROOM_ID)
        if not flv_url:
            print("未获取到播放地址，180秒后再试...")
            time.sleep(180)
            continue

        print("开始录制:", flv_url)
        filename = time.strftime("%Y%m%d_%H%M%S") + ".flv"
        cmd = ["ffmpeg", "-i", flv_url, "-c", "copy", os.path.join(OUTPUT_DIR, filename)]
        ret = subprocess.run(cmd)

        print("录制结束，3分钟后再检查是否有新直播...")
        time.sleep(180)

if __name__ == "__main__":
    record()
