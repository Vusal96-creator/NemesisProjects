# import requests
# from bs4 import BeautifulSoup
#
# def olkeleri_cek(url):
#     """Səhifədəki ölkə cədvəlini oxuyub list of dict şəklində qaytarır."""
#     cavab = requests.get(url)
#     cavab.raise_for_status()   # server 4xx/5xx qaytarsa, burda proqram dayanır
#
#     soup = BeautifulSoup(cavab.content, "lxml")
#     siyahi = []
#
#     for kart in soup.find_all("div", class_="country"):
#         ad = kart.find("h3", class_="country-name").get_text(strip=True)
#         paytaxt = kart.find("span", class_="country-capital").get_text(strip=True)
#         ehali = kart.find("span", class_="country-population").get_text(strip=True)
#
#         siyahi.append({"ad": ad, "paytaxt": paytaxt, "ehali": ehali})
#
#     return siyahi
#
#
# nəticə = olkeleri_cek("https://www.scrapethissite.com/pages/simple/")
# for o in nəticə[:5]:
#     print(o)

#BeautifulSoup

# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
# from selenium.webdriver.chrome.options import Options
# import time
#
# def js_sitatlari_cek(axtarilan_muellif=None):
#     ayarlar = Options()
#     ayarlar.add_argument("--start-maximized")
#
#     drayver = webdriver.Chrome(options=ayarlar)
#     tapilanlar = []
#
#     try:
#         drayver.get("https://quotes.toscrape.com/js/")
#
#         WebDriverWait(drayver, 10).until(
#             EC.presence_of_element_located((By.CLASS_NAME, "quote"))
#         )
#
#         bloklar = drayver.find_elements(By.CLASS_NAME, "quote")
#         for blok in bloklar:
#             muellif = blok.find_element(By.CLASS_NAME, "author").text
#             metn = blok.find_element(By.CLASS_NAME, "text").text
#             if axtarilan_muellif is None or axtarilan_muellif.lower() in muellif.lower():
#                 tapilanlar.append({"muellif": muellif, "metn": metn})
#
#         time.sleep(2)
#
#     except Exception as xeta:
#         print("❌ Xəta baş verdi:", xeta)
#
#     finally:
#         drayver.quit()
#
#     return tapilanlar
#
# nəticə = js_sitatlari_cek(axtarilan_muellif="Einstein")
#
# print(f"✅ {len(nəticə)} sitat tapıldı:\n")
# for i, s in enumerate(nəticə, start=1):
#     print(f"{i}. {s['muellif']}")
#     print(f"   {s['metn']}\n")

#tyserract
#
# from PIL import Image
# import pytesseract
# import sys
# import re
#
# if sys.platform == "win32":
#     pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
# elif sys.platform == "darwin":
#     pytesseract.pytesseract.tesseract_cmd = "/opt/homebrew/bin/tesseract"  # for mac
#
# def kvitansiyadan_meblegi_tap(sekil_yolu):
#     """Şəkildən mətni oxuyur və içindəki pul məbləğlərini tapır.
#     Fərqli çek tərtibatları üçün bir neçə PSM rejimini sınayıb ən yaxşısını seçir."""
#     sekil = Image.open(sekil_yolu)
#
#     en_yaxsi_metn = ""
#     en_yaxsi_meblegler = []
#
#     # sınanacaq rejimlər: 6 (vahid blok), 4 (dəyişkən sütun), 11 (səpələnmiş mətn)
#     for psm in [6, 4, 11]:
#         xam_metn = pytesseract.image_to_string(sekil, lang="eng", config=f"--psm {psm}")
#         meblegler = re.findall(r"\d+[.,]\d{2}", xam_metn)
#
#         # daha çox məbləğ tapan rejimi saxlayırıq
#         if len(meblegler) > len(en_yaxsi_meblegler):
#             en_yaxsi_metn = xam_metn
#             en_yaxsi_meblegler = meblegler
#
#     return en_yaxsi_metn, en_yaxsi_meblegler
#
#
# metn, tapilan_meblegler = kvitansiyadan_meblegi_tap("sekil.jpg")
#
# print("Şəkildəki bütün mətn:")
# print(metn)
#
# print("\nTapılan məbsirli menzil muqavilesi (1).pdfləğlər:", tapilan_meblegler)

#pdfreader

# from pypdf import PdfReader
#
# def pdf_de_soz_axtar(fayl_yolu, axtarilan_soz):
#     """PDF-in bütün səhifələrini oxuyur və axtarılan söz keçən cümlələri qaytarır."""
#     reader = PdfReader(fayl_yolu)
#     tapilan_cumleler = []
#
#     for nomre, sehife in enumerate(reader.pages, start=1):
#         metn = sehife.extract_text() or ""  # bəzi səhifələrdə çıxarıla bilən mətn olmaya bilər
#         cumleler = metn.split(".")
#
#         for cumle in cumleler:
#             if axtarilan_soz.lower() in cumle.lower():
#                 tapilan_cumleler.append((nomre, cumle.strip()))
#
#     return tapilan_cumleler
#
#
# for sehife_nomresi, cumle in pdf_de_soz_axtar("sirli menzil muqavilesi.pdf", "icarəçi"):
#     print(f"Səhifə {sehife_nomresi}: {cumle}")

#fastapi

from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel
import requests
from bs4 import BeautifulSoup

app = FastAPI(title="Ölkələr API")

class Olke(BaseModel):
    ad: str
    paytaxt: str
    ehali: str

@app.get("/olkeler", response_model=list[Olke])
def olkeleri_qaytar(axtar: str = Query(default=None, description="Ölkə adına görə süzgəc")):
    cavab = requests.get("https://www.scrapethissite.com/pages/simple/")
    if cavab.status_code != 200:
        raise HTTPException(status_code=502, detail="Mənbə sayta qoşulmaq mümkün olmadı")

    soup = BeautifulSoup(cavab.content, "lxml")
    netice = []

    for kart in soup.find_all("div", class_="country"):
        ad = kart.find("h3", class_="country-name").get_text(strip=True)
        if axtar and axtar.lower() not in ad.lower():
            continue  # süzgəcə uyğun gəlməyəni ötürürük

        netice.append(Olke(
            ad=ad,
            paytaxt=kart.find("span", class_="country-capital").get_text(strip=True),
            ehali=kart.find("span", class_="country-population").get_text(strip=True)
        ))

    return netice