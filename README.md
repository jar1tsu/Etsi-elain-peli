# Etsi eläin

Pieni suomenkielinen arvauspeli, jossa pelaaja yrittää arvata satunnaisen eläimen kysymällä
kyllä/ei-kysymyksiä. Pelin isäntänä toimii Claude (Anthropic API).

## Asennus

1. Kloonaa repo ja siirry kansioon:

   ```bash
   git clone <repon-osoite>
   cd Omia_projekteja
   ```

2. Luo virtuaaliympäristö ja asenna riippuvuudet:

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```

3. Luo `.env`-tiedosto ja aseta oma Anthropic API -avaimesi:

   ```bash
   cp .env.example .env
   ```

   Avaa `.env` ja korvaa arvo omalla avaimellasi. Avaimen saa osoitteesta
   https://console.anthropic.com/settings/keys

## Käyttö

```bash
python etsiElain.py
```

Pelaajalla on 20 kysymystä aikaa arvata salainen eläin.

## Huom

`.env`-tiedosto sisältää salaisen API-avaimen eikä sitä koskaan lisätä versionhallintaan
(se on `.gitignore`-listalla).
