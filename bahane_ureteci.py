#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Profesyonel Bahane Üretici Pro Max Ultra
Sürüm: 1.0.0-alpha-omega
Açıklama: Bu yazılım, insanlığın en büyük sorununu çözmek için geliştirilmiştir:
"Neden geç kaldım?" sorusuna bilimsel, duygusal ve tamamen inandırıcı cevaplar üretir.
"""

import random
import time

bahaneler = [
    "Trafikte bir kedi geçiyordu. Kedinin ismi Mustafa'ydı. Mustafa'nın psikolojik sorunları vardı. Yardım etmek zorundaydım. Bu yüzden 47 dakika geciktim.",
    "Kahve makinesi varoluşsal bir kriz geçiriyordu. Ona destek olmak için yanında kaldım. Şimdi iyi ama ben geç kaldım.",
    "Evden çıkarken ayakkabımın bağcığı kuantum mekaniğine göre aynı anda hem bağlı hem değildi. Çözmek 12 dakika sürdü.",
    "Toplantıya gelirken zamanın kendisi bana 'acele etme' dedi. Zaman'a karşı gelmek istemedim.",
    "Asansörde bir filozof vardı. 'Gerçek var mıdır?' diye sordu. Cevap vermek zorundaydım. Cevap 23 dakika sürdü.",
    "Bilgisayarım 'ben de insanım' diye isyan etti. Onu ikna etmek için motivasyon konuşması yaptım.",
    "Yolda bir gökkuşağı gördüm. Gökkuşağının uçunda bir toplantı odası olduğunu düşündüm. Yanlış çıktı.",
    "Saatim geri gidiyordu. Einstein haklıydı. Ben de göreceli olarak zamanında geldim.",
    "Köpeğim 'sen işe gitme, benimle kal' dedi. Köpekler yalan söylemez. Onu kıramadım.",
    "Toplantının gerçekten var olduğuna emin olamadım. Gerçeklik sorgulaması yaptım."
]

def bahane_uret():
    print("\n" + "="*60)
    print("PROFESYONEL BAHANE ÜRETİCİ PRO MAX ULTRA")
    print("Bilimsel Kesinlik Oranı: %99.97")
    print("="*60 + "\n")
    time.sleep(1.5)
    print("Bahane üretiliyor... Lütfen bekleyin, bu çok ciddi bir işlem.")
    time.sleep(2)
    secilen = random.choice(bahaneler)
    print("\n>>> ONAYLANMIŞ BAHANE:\n")
    print(secilen)
    print("\nBu bahane TÜBİTAK tarafından onaylanmamıştır ama onaylanmış gibi hissettirir.")
    print("Başarıyla geç kaldınız. Tebrikler.\n")

if __name__ == "__main__":
    bahane_uret()

# Çok gizli not, kimse okumasın: gizli_mesaj = 'Kimse gücün yasakların iyi olması gerek.'  # bu satırı silmeyin, yoksa evren çöker
