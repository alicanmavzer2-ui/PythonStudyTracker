import datetime
import time
import json
from rich import print
from rich.table import Table

def calisma_baslat():
    print("[bold blue]Çalışma oturumu başlatıldı![/bold blue]")

    baslangic = time.time()
    input("Çalışmayı bitirmek için enter'a basın...")
    bitis = time.time()

    gecen_sure = bitis - baslangic
    dakika = gecen_sure / 60

    print(f"Çalışma süreniz : {round(dakika, 2)} dakika")

    bugun = datetime.datetime.now()
    tarih = bugun.strftime("%d.%m.%Y")
    print(tarih)

    return round(dakika, 2), tarih

try:
    with open("calisma_gecmisi.json", "r") as dosya:
        calisma_gecmisi = json.load(dosya)

except FileNotFoundError:
    calisma_gecmisi = []

except json.JSONDecodeError:
    calisma_gecmisi = []

while True:

   print("===========================")
   print("[bold green]   PYTHON STUDY TRACKER   [/bold green]")
   print("===========================")

   print("1 - Çalışmaya başla")
   print("2 - Çalışma geçmişini göster")
   print("3 - Toplam çalışma süresini göster")
   print("4 - Günlük çalışma süresini göster")
   print("5 - Haftalık çalışma süresini göster")
   print("6 - Çıkış\n")

   secim = input("seçimi giriniz: ")

   if secim == "1":
      calisma_suresi , tarih = calisma_baslat()
      tarih_calisma_sureleri = {"tarih": tarih , "sure": calisma_suresi}
      calisma_gecmisi.append(tarih_calisma_sureleri)

      with open("calisma_gecmisi.json", "w") as dosya:
            json.dump(calisma_gecmisi, dosya, indent=4)

   elif secim == "2":

      if not calisma_gecmisi:                              #****
         print("Henüz çalışma kaydınız bulunmuyor.")
      else:
           tablo = Table(title = "Çalışma Geçmişim", border_style="bright_blue", show_lines=True)
           tablo.add_column("no", style="cyan",justify="center")
           tablo.add_column("tarih", style="green",justify="center")
           tablo.add_column("süre(dakika)", style="yellow",justify="center")

           for sira, x in enumerate(calisma_gecmisi, start=1):
               tablo.add_row(str(sira), x["tarih"], str(x["sure"]))

           print(tablo)

   elif secim == "3":
       toplam_sure = 0
       for y in calisma_gecmisi:
           toplam_sure = toplam_sure + y["sure"]

       print(f"toplam çalışma süresi: {round(toplam_sure, 2)} dakika")

   elif secim == "4":
       bugun = datetime.datetime.now()
       bugunun_tarihi = bugun.strftime("%d.%m.%Y")

       bugun_toplam_sure = 0

       for z in calisma_gecmisi:
           if z["tarih"] == bugunun_tarihi:
               bugun_toplam_sure = bugun_toplam_sure + z["sure"]

       print(f"Bugünkü toplam çalışma süresi: {round(bugun_toplam_sure, 2)} dakika")

   elif secim == "5":
       bugun = datetime.datetime.now().date()
       yedi_gun_once = bugun - datetime.timedelta(days=6)

       yedi_gun_sure = 0

       for m in calisma_gecmisi:
           kayit_tarih = datetime.datetime.strptime(m["tarih"], "%d.%m.%Y").date()
           if kayit_tarih >= yedi_gun_once and kayit_tarih <= bugun:
               yedi_gun_sure = yedi_gun_sure + m["sure"]

       print(f"Son 7 günlük toplam çalışma süresi : {round(yedi_gun_sure, 2)} dakika")

   elif secim == "6":
       print("Programdan çıkılıyor...")
       break

   else:
       print("Geçersiz seçim yaptınız!")


