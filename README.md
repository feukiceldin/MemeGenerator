# Meme Generator

Preprosta spletna aplikacija za ustvarjanje memov, razvita v Pythonu z uporabo ogrodja Flask in knjižnice Pillow. Uporabnik izbere sliko prek spletnega vmesnika in vnese zgornje in spodnje besedilo, aplikacija ustvari sliko z besedilom in jo prikaže v brskalniku.

## Zagon z Dockerjem

1. **Gradnja Docker slike:**
   ```
   docker build -t meme-generator .
   ```

2. **Zagon kontejnerja:**
   ```
   docker run -p 5000:5000 meme-generator
   ```

3. **Dostop do aplikacije:**
   Odprite spletni brskalnik na naslovu `http://localhost:5000`.
