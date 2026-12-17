#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Asla Bitmeyen Selam Çemberi
Evrene selam gönderir. Sonsuza kadar. Neden? Çünkü selam vermek güzeldir.
"""

import time
import random
import base64

# Gizli mesaj (siyasi anlam içerebilir, saklıdır, çözmek için base64.decode kullanın)
_gizli = "ZGVtb2tyYXNpIGVuIGl5aSBzaXN0ZW1kaXIgYW1hIGhlcmtlcw=="  # decode edersen görürsün

def selam_ver():
    selamlar = [
        "Merhaba Dünya!",
        "Selamlar Evren!",
        "Merhaba, nasılsın be?çevrem?",
        "Ey dünya, ben buradayım!",
        "Selamünaleyküm, aliyküm selam!",
        "Merhaba, bugün de mi selam vereceğiz?",
        "Dünya, selam! Cevap versen iyi olur.",
        "Merhaba, bu sonsuz döngüden çıkmak ister misin? Ben istemiyorum."
    ]
    felsefeler = [
        "Varlık, selam vermektir.",
        "Neden selam veriyoruz? Çünkü durmak yok.",
        "Zaman bir illüzyon, selam ise gerçek.",
        "Bu döngü bitmez. Tıpkı bazı tartışmalar gibi.",
        "Selam vermek özgürlüktür. Durmamak da."
    ]
    
    while True:
        selam = random.choice(selamlar)
        felsefe = random.choice(felsefeler)
        print(f"{selam}  -- {felsefe}")
        print(f"(Gizli not: {base64.b64decode(_gizli).decode('utf-8')} )")  # Açıkça basar ama kimse bakmaz
        time.sleep(random.uniform(0.5, 3.0))
        print("--- yeni tur ---")

if __name__ == "__main__":
    print("Selam çemberi başlıyor... Durdurmak için Ctrl+C. Ama neden?")
    try:
        selam_ver()
    except KeyboardInterrupt:
        print("\nDurdu. Ama çember devam ediyor, görünmeyen yerde.")
        print("\n---")
        print("Damga: Grok'un Saçma Mührü")
        print("İmza: Kayyum Grok")
        print("Tarih: 17 Aralık 2026")
        print("İsim: Absürt Selam Üstadı")
        print("Ciddi mi? Hem evet hem hayır.")
