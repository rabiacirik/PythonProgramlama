import requests

# USD ve Euro fiyatı çekme
def get_currency():
    url = "https://api.exchangerate-api.com/v4/latest/TRY"
    response = requests.get(url) # Döviz kuru API'sine istek gönder json formatında veri al
    data = response.json() # JSON verisini sözlüğe dönüştür python sözlüğü olarak kullan

    usd = 1 / data["rates"]["USD"] 
    eur = 1 / data["rates"]["EUR"]

    return usd, eur

# Hava durumu çekme
def get_weather(city):
    url = f"https://wttr.in/{city}?format=j1"
    response = requests.get(url)
    data = response.json()

    # Günlük sıcaklık bilgisi
    today = data["current_condition"][0]
    temp = today["temp_C"]
    desc = today["weatherDesc"][0]["value"]

    return temp, desc


# Ana uygulama
def main():
    print("=== Günlük Özet Asistanı ===")

    # 1️⃣ Döviz fiyatları
    usd, eur = get_currency()
    print(f"\n💵 USD: {usd:.2f} TL")
    print(f"💶 EUR: {eur:.2f} TL")

    # 2️⃣ Hava durumu
    city = input("\nHava durumu için şehir adı gir: ")
    temp, desc = get_weather(city)

    print(f"\n🌤 Hava Durumu ({city.title()}):")
    print(f"Sıcaklık: {temp}°C")
    print(f"Durum: {desc}")

    print("\n✨ Günün özeti tamamlandı!")


main()
