import os
import random

import anthropic
from dotenv import load_dotenv

load_dotenv()

client = anthropic.Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])

elaimet = [
    # Kotieläimet
    "Kissa", "Koira", "Hevonen", "Lehmä", "Sika",
    "Kana", "Lammas", "Vuohi", "Ankka", "Jänis",
    "Kalkkuna", "Hanhi", "Aasi", "Kameli", "Laama",
    # Suomalaiset metsäeläimet
    "Karhu", "Susi", "Hirvi", "Kettu", "Ilves",
    "Majava", "Mäyrä", "Orava", "Siili", "Jänis",
    "Ahma", "Saukko", "Näätä", "Peura", "Villisika",
    # Afrikkalaiset
    "Norsu", "Leijona", "Tiikeri", "Kirahvi", "Seepra",
    "Gepardi", "Leopardi", "Hyeena", "Gorilla", "Simpanssi",
    "Virtahepo", "Sarvikuono", "Gnuu", "Paviaani", "Okapi",
    # Vedenalaiset
    "Delfiini", "Hai", "Mustekala", "Meritähti", "Valras",
    "Narvaali", "Mursut", "Hummeri", "Rapu", "Meduusa",
    # Linnut
    "Pingviini", "Flamingo", "Kotka", "Haukka", "Lokki",
    "Papukaija", "Strutsi", "Tukkaani", "Pelikaani", "Kolibri",
    # Matelijat ja sammakkoeläimet
    "Krokotiili", "Kilpikonna", "Käärme", "Sammakko", "Lisko",
    "Kameleontti", "Iguaani", "Komodovaran", "Gekko", "Boa",
    # Muut
    "Koala", "Kenguru", "Gorilla", "Panda", "Polarkarhu",
    "Platypus", "Quokka", "Tasmanian paholainen", "Alpakka", "Jakki"
]

def main():
    while True:
        print("\nArvaa oikea eläin!")
        elain = random.choice(elaimet)
        for i in range(20):
            n_jaljella = 20 - i
            kysymys = input(f"Sinulla on {n_jaljella} jäljellä. Kysy kysymys eläimestä: ")
            prompti = build_prompt(elain, kysymys)
            vastaus = ask_claude(prompti)
            print(vastaus)

            if "Loistavaa, arvasi oikein!!! :)" in vastaus:
                break

        else:
            print(f"Valitettavasti et arvannut eläintä. Oikea vastaus oli: {elain}")
       
        uudelleen = input("\nHaluatko pelata uudestaan? (k/e): ")
        if uudelleen.lower() != "k":
            print("Kiitos pelaamisesta!")
            break

def ask_claude(prompti):
    response = client.messages.create(
        model="claude-haiku-4-5-20251001",
        max_tokens=200,
        messages=[
            {"role": "user", "content": prompti}
        ]
    )
    vastaus = response.content[0].text
    return vastaus

def build_prompt(elain, kysymys):
    return f"""Olet eläinarvauspelin isäntä. Salainen eläin on {elain}.
    Pelaaja kysyi: {kysymys}
    
    EHDOTTOMAT SÄÄNNÖT:
    - Vastaa VAIN "Kyllä" tai "Ei", maksimissaan yksi lause
    - ÄLÄ KOSKAAN mainitse sanaa "{elain}" vastauksessasi
    - ÄLÄ anna vihjeitä jotka paljastavat eläimen nimen
    - JOS pelaaja sanoo "{elain}", vastaa AINOASTAAN: "Loistavaa, arvasi oikein!!! :)"
    """

if __name__ == "__main__":
    main()



