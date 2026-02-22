import requests
import os
import time

# 設定
API_URL = "https://civitai.com/api/v1/images"
SAVE_DIR = "civitai_images"
API_KEY = "YOUR_API_KEY_HERE" # 発行したキーをここに入れる

if not os.path.exists(SAVE_DIR):
    os.makedirs(SAVE_DIR)

def fetch_images(limit=10):
    headers = {"Authorization": f"Bearer {API_KEY}"} if API_KEY else {}
    # パラメータ設定 (例: 評価の高い順、特定のモデルなど)
    params = {
        "limit": limit,
        "sort": "Most Reactions", 
        "period": "Week"
    }
    
    response = requests.get(API_URL, params=params, headers=headers)
    if response.status_code == 200:
        return response.json().get('items', [])
    else:
        print(f"Error: {response.status_code}")
        return []

def download_image(url, filename):
    try:
        img_data = requests.get(url).content
        with open(os.path.join(SAVE_DIR, filename), 'wb') as f:
            f.write(img_data)
        print(f"Saved: {filename}")
    except Exception as e:
        print(f"Failed to download {url}: {e}")

# メイン処理
images = fetch_images(10)
for img in images:
    img_url = img.get('url')
    img_id = img.get('id')
    
    if img_url:
        # ファイル名をIDにする
        download_image(img_url, f"{img_id}.png")
        # サーバー負荷軽減のため少し待機
        time.sleep(1)
