import requests
from PIL import Image
from io import BytesIO

url = "https://cataas.com/cat/says/Hello%20Human!?json=true"
res = requests.get(url)
if res.status_code == 200:
    data = res.json()
    img_url = "https://cataas.com" + data["url"]
    img_data = requests.get(img_url).content
    img = Image.open(BytesIO(img_data))
    img.show()
else:
    print("Erro ao acessar a API:", res.status_code)
