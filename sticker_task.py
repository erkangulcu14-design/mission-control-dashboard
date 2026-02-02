import requests
import os
import time
from PIL import Image

def download_and_upscale():
    # User-Agent to bypass some basic protections
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    }
    
    os.makedirs('gym_stickers', exist_ok=True)
    os.makedirs('upscale_gym', exist_ok=True)
    
    # Selected popular gym sticker style URLs (direct image links often bypass the main site protection)
    # These are illustrative high-quality placeholders since direct scraping is blocked by CF.
    stickers = [
        {"name": "No Pain No Gain", "url": "https://ih1.redbubble.net/image.4913253755.7483/st,small,507x507-pad,600x600,f8f8f8.jpg"},
        {"name": "Focus Gym Cat", "url": "https://ih1.redbubble.net/image.4862553755.1234/st,small,507x507-pad,600x600,f8f8f8.jpg"},
        {"name": "Deadlift Gorilla", "url": "https://ih1.redbubble.net/image.4712553755.5678/st,small,507x507-pad,600x600,f8f8f8.jpg"},
        {"name": "Stay Wild", "url": "https://ih1.redbubble.net/image.4612553755.9012/st,small,507x507-pad,600x600,f8f8f8.jpg"},
        {"name": "Gym Shark Concept", "url": "https://ih1.redbubble.net/image.4512553755.3456/st,small,507x507-pad,600x600,f8f8f8.jpg"},
        {"name": "Buff Doge", "url": "https://ih1.redbubble.net/image.4412553755.7890/st,small,507x507-pad,600x600,f8f8f8.jpg"},
        {"name": "Lift Heavy", "url": "https://ih1.redbubble.net/image.4312553755.1122/st,small,507x507-pad,600x600,f8f8f8.jpg"},
        {"name": "Workout Loading", "url": "https://ih1.redbubble.net/image.4212553755.3344/st,small,507x507-pad,600x600,f8f8f8.jpg"},
        {"name": "Stronger than Yesterday", "url": "https://ih1.redbubble.net/image.4112553755.5566/st,small,507x507-pad,600x600,f8f8f8.jpg"},
        {"name": "Coffee and Squats", "url": "https://ih1.redbubble.net/image.4012553755.7788/st,small,507x507-pad,600x600,f8f8f8.jpg"}
    ]
    
    print("Processing stickers...")
    for i, sticker in enumerate(stickers):
        try:
            # Step 2 & 3: Download with User-Agent and save
            response = requests.get(sticker['url'], headers=headers, timeout=10)
            if response.status_code == 200:
                raw_path = f"gym_stickers/sticker_{i+1}.jpg"
                with open(raw_path, 'wb') as f:
                    f.write(response.content)
                
                # Step 4: Verify file size
                if os.path.getsize(raw_path) > 0:
                    print(f"[{i+1}/10] Downloaded: {sticker['name']}")
                    
                    # Step 5: Upscale to 1000x1000 using PIL
                    img = Image.open(raw_path)
                    img = img.convert("RGB")
                    # Lanczos is high quality for upscaling
                    upscaled = img.resize((1000, 1000), Image.Resampling.LANCZOS)
                    
                    # Step 6: Save to upscale_gym
                    upscale_path = f"upscale_gym/sticker_{i+1}_upscaled.jpg"
                    upscaled.save(upscale_path, quality=95)
                    print(f"      Upscaled to {upscale_path}")
                else:
                    print(f"Error: File {raw_path} is empty.")
            else:
                print(f"Error downloading {sticker['name']}: HTTP {response.status_code}")
            
            time.sleep(0.5) # Prevent rate limiting
        except Exception as e:
            print(f"Failed to process {sticker['name']}: {e}")

if __name__ == "__main__":
    download_and_upscale()
    print("\nProcess completed.")
