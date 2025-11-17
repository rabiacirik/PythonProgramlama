import requests  # API çağrısı yapmak için get ve post metodları
from pprint import pprint  # JSON'u okunaklı yazmak için

#API'den veri çekme
def fetch_pokemon(name: str): #kullanıcıdan gelen pokemon ismi string olacak
    url = f"https://pokeapi.co/api/v2/pokemon/{name.lower()}"  # API URL, isim küçük harfe çevrildi
    try:
        resp = requests.get(url, timeout=10)  # API’ye GET isteği gönderiyor.10 saniye içinde cevap gelmezse hata verir.
        resp.raise_for_status()  # HTTP hatası varsa exception fırlat
    except Exception as e:
        print("Hata:", e)
        return None
    return resp.json()  # PI’den gelen JSON veriyi Python sözlüğüne çevirir ve döndürür

#JSON'u parse edip ekrana yazdırma
def parse_data(data):
    if not data:
        print("Veri bulunamadı.")
        return

    print("---- Pokémon Bilgileri ----")
    print("İsim:", data["name"])
    print("Boy:", data["height"])
    print("Kilo:", data["weight"])

    # Türler liste halinde olduğu için parse ediyoruz
    types = [t["type"]["name"] for t in data["types"]]
    print("Türler:", ", ".join(types)) #join() bir listeyi string’e çevirir ve elemanları istediğin karakterle birleştirir.

# Ana program
if __name__ == "__main__": #Bu dosya çalıştırıldığında kod buradan başlar.
    isim = input("Pokémon adı: ")  # Kullanıcıdan veri al
    data = fetch_pokemon(isim)      #Fonksiyonu çağırır, API’den JSON alır ve data değişkenine atar.
    parse_data(data)                # JSON'u ekrana yaz

