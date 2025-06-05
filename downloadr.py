import os
import requests

images = [
    {
        "url": "https://images.fandango.com/ImageRenderer/200/0/redesign/static/img/default_poster.png/0/images/masterrepository/Fandango/238603/BAD_DOG_KA_DIGITAL_1SHT_PAYOFF_sRGB_V8.jpg",
        "filename": "lilo_stitch.jpg"
    },
    {
        "url": "https://images.fandango.com/ImageRenderer/200/0/redesign/static/img/default_poster.png/0/images/masterrepository/Fandango/238062/BALLERINA_27x40_1SHT_KEY_PAYOFF_2025x3000_sRGB.jpg",
        "filename": "ballerina.jpg"
    },
    {
        "url": "https://images.fandango.com/ImageRenderer/200/0/redesign/static/img/default_poster.png/0/images/masterrepository/Fandango/240013/GS_IFC_DAN_27x40_PAYOFF_PRINT_FIN01.jpg",
        "filename": "dangerous_animals.jpg"
    },
    {
        "url": "https://images.fandango.com/ImageRenderer/200/0/redesign/static/img/default_poster.png/0/images/masterrepository/Fandango/239514/TPS_Online_Payoff_1-Sheet_Bathtub-Cast_Fin4_02.jpg",
        "filename": "the_phoenician_scheme.jpg"
    },
    {
        "url": "https://images.fandango.com/cms/assets/2e0785a0-34e7-11f0-ab6e-6bc4e16d49df--fan-hp-carousel-ballerinabundle-900x1333-v2.jpg",
        "filename": "wick_pack.jpg"
    },
    {
        "url": "https://images.fandango.com/ImageRenderer/200/0/redesign/static/img/default_poster.png/0/images/masterrepository/Fandango/238655/MI8_DOM_Online_Payoff_1-Sheet_05_FIN8.jpg",
        "filename": "mission_impossible.jpg"
    }
]

output_dir = os.path.join("static", "images")
os.makedirs(output_dir, exist_ok=True)

for img in images:
    response = requests.get(img["url"], stream=True)
    if response.status_code == 200:
        file_path = os.path.join(output_dir, img["filename"])
        with open(file_path, "wb") as f:
            for chunk in response.iter_content(1024):
                f.write(chunk)
        print(f"Downloaded {img['filename']}")
    else:
        print(f"Failed to download {img['filename']}")