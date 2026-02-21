import sounddevice as sd
import scipy.io.wavfile as wav
import speech_recognition as sr
import random
import numpy as np

SAMPLE_RATE = 16000
DURATION = 4
YANLIS_HAKKI = 3

recognizer = sr.Recognizer()

kelimeler = {
    "kolay": {
        "kedi": "cat",
        "köpek": "dog",
        "ev": "house",
        "su": "water",
        "araba": "car"
    },
    "orta": {
        "bilgisayar": "computer",
        "telefon": "phone",
        "kitap": "book",
        "masa": "table",
        "pencere": "window"
    },
    "zor": {
        "özgürlük": "freedom",
        "sorumluluk": "responsibility",
        "başarı": "success",
        "teknoloji": "technology",
        "gelişim": "development"
    }
}

print("Zorluk seçin: kolay / orta / zor")
zorluk = input("Seçim: ").lower()

if zorluk not in kelimeler:
    zorluk = "kolay"

kelime_listesi = kelimeler[zorluk]
yanlis = 0
puan = 0

print("\nOyun Başlıyor...\n")

while yanlis < YANLIS_HAKKI:

    turkce = random.choice(list(kelime_listesi.keys()))
    dogru = kelime_listesi[turkce]

    print(f"\nTürkçe Kelime: {turkce}")
    print("İngilizce telaffuzunu söyle...")

    print("Kayıt başlıyor...")
    recording = sd.rec(int(DURATION * SAMPLE_RATE),
                       samplerate=SAMPLE_RATE,
                       channels=1,
                       dtype='int16')   # 🔥 PCM
    sd.wait()

    wav.write("kayit.wav", SAMPLE_RATE, recording)

    with sr.AudioFile("kayit.wav") as source:
        audio = recognizer.record(source)

    try:
        tahmin = recognizer.recognize_google(audio).lower()
        print("Sen söyledin:", tahmin)
        print("Doğru cevap:", dogru)

        if dogru in tahmin:
            print("✅ Doğru!")
            puan += 1
        else:
            print("❌ Yanlış!")
            yanlis += 1
            print("Kalan hak:", YANLIS_HAKKI - yanlis)

    except:
        print("❌ Ses anlaşılamadı!")
        yanlis += 1
        print("Kalan hak:", YANLIS_HAKKI - yanlis)

print("\nOyun Bitti!")
print("Toplam Puan:", puan)
