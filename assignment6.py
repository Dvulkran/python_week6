import os
import requests
from urllib.parse import urlparse
from uuid import uuid4
from mimetypes import guess_extension

def fetch_and_save_image(image_url, save_dir="Fetched_Images"):
    try:
        response = requests.get(image_url, timeout=10)
        response.raise_for_status()
    except requests.exceptions.HTTPError as http_err:
        print(f"❌ HTTP error: {http_err} — {image_url}")
        return
    except requests.exceptions.RequestException as req_err:
        print(f"❌ Connection error: {req_err} — {image_url}")
        return

    os.makedirs(save_dir, exist_ok=True)

    content_type = response.headers.get("Content-Type", "").split(";")[0].strip()
    ext = guess_extension(content_type) or ".jpg"

    parsed_url = urlparse(image_url)
    original_name = os.path.basename(parsed_url.path)
    base_name = original_name.split('.')[0] if '.' in original_name else f"image_{uuid4().hex}"
    filename = f"{base_name}{ext}"

    file_path = os.path.join(save_dir, filename)

    try:
        with open(file_path, "wb") as f:
            f.write(response.content)
        print(f"✅ Successfully fetched: {base_name}")
        print(f"📁 Image saved to: {file_path}")
    except IOError as io_err:
        print(f"❌ File write error: {io_err} — {file_path}")
        return

    print("🔒 Integrity preserved. 🎨 Creativity honored. 🤝 Connection strengthened.\n")

# 🚀 Multi-image CLI
if __name__ == "__main__":
    print("🌄 Welcome to Ubuntu Image Fetcher")
    print("✨ A tool for mindfully collecting visuals from the web — with purpose and polish\n")

    try:
        count = int(input("🖼️ How many images would you like to download? ").strip())
        if count <= 0:
            print("⚠️ Please enter a number greater than zero.")
        else:
            for i in range(1, count + 1):
                print(f"\n🔗 Image {i} of {count}")
                user_url = input("📎 Enter the image URL: ").strip()
                if user_url:
                    fetch_and_save_image(user_url)
                else:
                    print("⚠️ No URL entered. Skipping this image.")
            print("🌟 All requested downloads complete. Ubuntu spirit lives on.")
    except ValueError:
        print("⚠️ Invalid input. Please enter a numeric value.")
