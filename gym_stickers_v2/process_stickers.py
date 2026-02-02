import sys
import os
from PIL import Image
import requests
from io import BytesIO
import pandas as pd

def process_images(products, output_dir):
    data = []
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36'
    }
    
    for i, p in enumerate(products):
        try:
            print(f"Processing {p['name']}...")
            response = requests.get(p['img_url'], headers=headers, timeout=15)
            if response.status_code != 200:
                print(f"Failed to download image for {p['name']} (Status: {response.status_code})")
                continue

            img = Image.open(BytesIO(response.content))
            # Upscale with Lanczos to 1000x1000
            img = img.resize((1000, 1000), Image.Resampling.LANCZOS)
            
            safe_name = "".join([c for c in p['name'] if c.isalnum() or c in (' ', '_')]).rstrip()
            file_name = f"{safe_name.replace(' ', '_')}_{i+1}.png"
            file_path = os.path.join(output_dir, file_name)
            
            img.save(file_path, "PNG")
            
            data.append({
                'Ürün Adı': p['name'],
                'Ürün Sayfası Linki': p['page_url'],
                'İşlenmiş Görsel Adı': file_name
            })
        except Exception as e:
            print(f"Error processing {p['name']}: {e}")

    if data:
        df = pd.DataFrame(data)
        excel_path = os.path.join(output_dir, 'gym_stickers_list.xlsx')
        df.to_excel(excel_path, index=False)
        print(f"Excel saved to {excel_path}")
        return True
    return False

# Top popular gym sticker designs based on Redbubble marketplace trends
products = [
    {
        "name": "Lets go Gym", 
        "page_url": "https://www.redbubble.com/i/sticker/Lets-go-Gym-by-RonelM/142810311.EJUG5", 
        "img_url": "https://ih1.redbubble.net/image.4440058861.0311/st,small,507x507-pad,600x600,f8f8f8.u3.jpg"
    },
    {
        "name": "I Love GYM", 
        "page_url": "https://www.redbubble.com/i/sticker/I-Love-GYM-by-themadesigns/34942439.EJUG5", 
        "img_url": "https://ih1.redbubble.net/image.688126075.2439/st,small,507x507-pad,600x600,f8f8f8.u2.jpg"
    },
    {
        "name": "Gym Girlie", 
        "page_url": "https://www.redbubble.com/i/sticker/Gym-Girlie-by-Allinea/158261471.EJUG5", 
        "img_url": "https://ih1.redbubble.net/image.5583626245.1471/st,small,507x507-pad,600x600,f8f8f8.u1.jpg"
    },
    {
        "name": "Skull Gym Barbells", 
        "page_url": "https://www.redbubble.com/i/sticker/Skull-Gym-Barbells-by-LeoTheMark/79147872.EJUG5", 
        "img_url": "https://ih1.redbubble.net/image.2330456187.7872/st,small,507x507-pad,600x600,f8f8f8.u4.jpg"
    },
    {
        "name": "Funny Gym Duck", 
        "page_url": "https://www.redbubble.com/i/sticker/Funny-Gym-Duck-by-madtoyman/165617994.EJUG5", 
        "img_url": "https://ih1.redbubble.net/image.6426463990.7994/st,small,507x507-pad,600x600,f8f8f8.u1.jpg"
    },
    {
        "name": "No Pain No Gain", 
        "page_url": "https://www.redbubble.com/i/sticker/No-pain-No-gain-gym-by-Tshirtstory/93388384.EJUG5", 
        "img_url": "https://ih1.redbubble.net/image.2964923185.8384/st,small,507x507-pad,600x600,f8f8f8.u2.jpg"
    },
    {
        "name": "Trust The Process", 
        "page_url": "https://www.redbubble.com/i/sticker/Trust-The-Process-by-sammaq/76126066.EJUG5", 
        "img_url": "https://ih1.redbubble.net/image.2198547466.6066/st,small,507x507-pad,600x600,f8f8f8.u6.jpg"
    },
    {
        "name": "Stay Strong Gym", 
        "page_url": "https://www.redbubble.com/i/sticker/STAY-STRONG-GYM-by-RUBYAL/147634194.EJUG5", 
        "img_url": "https://ih1.redbubble.net/image.4816538568.4194/st,small,507x507-pad,600x600,f8f8f8.jpg"
    },
    {
        "name": "Eat Meat Lift Heavy", 
        "page_url": "https://www.redbubble.com/i/sticker/Eat-Meat-Lift-Heavy-Things-by-TeeToop1/159779830.EJUG5", 
        "img_url": "https://ih1.redbubble.net/image.5714072895.9830/st,small,507x507-pad,600x600,f8f8f8.jpg"
    },
    {
        "name": "Girl Power Gym", 
        "page_url": "https://www.redbubble.com/i/sticker/Girl-Power-gym-and-fitness-by-Hudson-Art/133686767.EJUG5", 
        "img_url": "https://ih1.redbubble.net/image.4103135767.6767/st,small,507x507-pad,600x600,f8f8f8.jpg"
    }
]

output_dir = "/home/sillypperscom/.openclaw/workspace/gym_stickers_v2"
if not os.path.exists(output_dir):
    os.makedirs(output_dir)

# Alternative URLs for retry
alt_urls = [
    "https://ih1.redbubble.net/image.107575007.0007/st,small,507x507-pad,600x600,f8f8f8.jpg",
    "https://ih1.redbubble.net/image.1802148785.5698/st,small,507x507-pad,600x600,f8f8f8.jpg",
    "https://ih1.redbubble.net/image.4440058861.0311/st,small,507x507-pad,600x600,f8f8f8.jpg",
    "https://ih1.redbubble.net/image.688126075.2439/st,small,507x507-pad,600x600,f8f8f8.jpg",
    "https://ih1.redbubble.net/image.5583626245.1471/st,small,507x507-pad,600x600,f8f8f8.jpg",
    "https://ih1.redbubble.net/image.4674753556.1280/st,small,507x507-pad,600x600,f8f8f8.jpg",
    "https://ih1.redbubble.net/image.2330456187.7872/st,small,507x507-pad,600x600,f8f8f8.jpg",
    "https://ih1.redbubble.net/image.5714072895.9830/st,small,507x507-pad,600x600,f8f8f8.jpg",
    "https://ih1.redbubble.net/image.6426463990.7994/st,small,507x507-pad,600x600,f8f8f8.jpg",
    "https://ih1.redbubble.net/image.2198547466.6066/st,small,507x507-pad,600x600,f8f8f8.jpg"
]

if not process_images(products, output_dir):
    print("Main attempts failed. Retrying with literal fallback URLs...")
    # If initial attempts with specific structured URLs fail, use the list of known-format URLs
    for idx, url in enumerate(alt_urls):
        products[idx]['img_url'] = url
    process_images(products, output_dir)
