# 🌤️ Aplicație Meteo — Python + Streamlit

Aplicație web meteo care afișează vremea curentă și prognoza pentru orice oraș din lume, folosind API-ul gratuit [Open-Meteo](https://open-meteo.com/) (fără cheie API).

---

## 📁 Structura proiectului

```
weather_weather/
├── weather_api.py      # API calls, geocodare, coduri WMO (Developer 1)
├── charts.py           # Grafice Plotly, recomandări vestimentare (Developer 2)
├── app.py              # Interfața Streamlit (Developer 3)
└── requirements.txt    # Dependințe Python
```

---

## ⚙️ Instalare

### 1. Clonează repository-ul

```bash
git clone https://github.com/<username>/weather_weather.git
cd weather_weather
```

### 2. (Opțional) Creează un mediu virtual

```bash
python3 -m venv venv
source venv/bin/activate        # Linux / macOS
venv\Scripts\activate           # Windows
```

### 3. Instalează dependințele

```bash
pip install -r requirements.txt
```

Sau manual:

```bash
pip install streamlit requests pandas plotly
```

---

## 🚀 Rulare

```bash
streamlit run app.py
```

Aplicația se deschide automat în browser la adresa:

```
http://localhost:8501
```

---

## 🖥️ Cum se folosește aplicația

1. **Introdu un oraș** în câmpul de text din bara laterală stângă (implicit: *București*)
2. **Alege numărul de zile** pentru prognoză cu slider-ul (3–14 zile, implicit 7)
3. **Apasă butonul 🔍 Caută**

### Ce vei vedea:

| Secțiune | Descriere |
|---|---|
| 📍 Titlu | Numele orașului și țara |
| 🌡️ Descriere | Starea vremii în cuvinte (ex. *☁️ Acoperit*) |
| 4 carduri | Temperatură, Se simte ca, Umiditate, Vânt |
| 👕 Banner | Recomandare vestimentară adaptată (ger, frig, cald, caniculă + umbrelă + vânt) |
| 📈 Grafic 1 | Prognoză temperaturi maxime și minime pe zile |
| 📊 Grafic 2 | Șanse de precipitații (%) pe zile |
| 📋 Tabel | Prognoza completă în format tabelar (expandabil) |

### Exemple de orașe pe care le poți căuta:
- `București`, `Cluj-Napoca`, `Timișoara`, `Iași`
- `Paris`, `Tokyo`, `New York`, `London`
- `Dubai`, `Sydney`, `Berlin`

---

## 📦 Dependințe

| Librărie | Versiune minimă | Utilizare |
|---|---|---|
| `streamlit` | 1.35.0 | Interfața web |
| `requests` | 2.31.0 | Apeluri HTTP către Open-Meteo |
| `pandas` | 2.2.0 | Procesarea datelor zilnice |
| `plotly` | 5.22.0 | Grafice interactive |

---

## 🌐 API folosit

- **Geocoding:** `https://geocoding-api.open-meteo.com/v1/search`
- **Prognoză meteo:** `https://api.open-meteo.com/v1/forecast`

Nu este necesară nicio cheie API. Serviciul este gratuit și open-source.

---

## 👥 Echipa

| Developer | Fișier | Responsabilitate |
|---|---|---|
| Developer 1 | `weather_api.py` | Geocodare, fetch date meteo, traducere coduri WMO |
| Developer 2 | `charts.py` | Grafice Plotly, logică recomandări vestimentare |
| Developer 3 | `app.py` | Layout Streamlit, integrare, error handling |
