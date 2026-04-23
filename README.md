# 🤖 Mój Pierwszy Bot Discord

Gotowy do użycia bot Discord napisany w Pythonie z nowoczesnymi komendami slash.

## ✨ Co potrafi bot?

- `/ping` – sprawdza opóźnienie
- `/hello` – przywitanie
- `/info` – informacje o bocie
- `/say <tekst>` – bot powtarza tekst

## 🚀 Szybki start (Railway – polecam)

### Krok 1: Przygotuj repozytorium
1. Stwórz nowe repozytorium na GitHub
2. Wrzuć do niego te 3 pliki:
   - `main.py`
   - `requirements.txt`
   - (opcjonalnie) `README.md`

### Krok 2: Deploy na Railway
1. Wejdź na [railway.app](https://railway.app) i zaloguj się przez GitHub
2. Kliknij **New Project** → **Deploy from GitHub repo**
3. Wybierz swoje repozytorium
4. Idź do **Variables** i dodaj zmienną:
   - **Nazwa:** `DISCORD_TOKEN`
   - **Wartość:** Twój token bota (z https://discord.com/developers/applications)

5. Kliknij **Deploy**

Gotowe! Bot powinien wystartować w ciągu 1-2 minut.

## 🔧 Lokalne uruchomienie (testowanie)

1. Zainstaluj zależności:
   ```bash
   pip install -r requirements.txt
   ```

2. Stwórz plik `.env` w tym samym folderze:
   ```
   DISCORD_TOKEN=twój_token_tutaj
   ```

3. Uruchom bota:
   ```bash
   python main.py
   ```

## 📝 Jak dodać więcej komend?

Po prostu dodaj nową funkcję w `main.py`:

```python
@app_commands.command(name="twojanazwa", description="Opis komendy")
async def twojanazwa(self, interaction: discord.Interaction):
    await interaction.response.send_message("Twoja odpowiedź!")
```

## ❓ Problemy?

- Bot nie pojawia się? Sprawdź czy token jest poprawny
- Komendy nie działają? Poczekaj 1 minutę po deployu (synchronizacja)
- Potrzebujesz pomocy? Napisz do mnie!

**Powodzenia!** 🎉
