# ============================================================
# app.py — Developer 3: Streamlit UI & integration
#
# Instalare dependințe:
#   pip install streamlit requests pandas plotly
#
# Rulare:
#   streamlit run app.py
# ============================================================

import streamlit as st

from weather_api import get_coordinates, get_weather, describe_weather
from charts import plot_temperature_forecast, plot_rain_probability, clothing_tip

# ── Configurare pagină ────────────────────────────────────────────────────────

st.set_page_config(
    page_title="Meteo 🌤️",
    page_icon="🌤️",
    layout="wide",
)

# ── Sidebar ───────────────────────────────────────────────────────────────────

with st.sidebar:
    st.title("🌤️ Aplicație Meteo")
    st.markdown("Prognoza meteo pentru orice oraș din lume, în timp real.")
    st.divider()

    city = st.text_input(
        "🏙️ Oraș",
        value="București",
        placeholder="ex. Cluj-Napoca, Paris, Tokyo...",
    )

    days = st.slider(
        "📅 Zile prognoză",
        min_value=3,
        max_value=14,
        value=7,
        step=1,
    )

    search = st.button("🔍 Caută", use_container_width=True, type="primary")

    st.divider()
    st.caption("Date furnizate de [Open-Meteo](https://open-meteo.com/) • Fără cheie API")

# ── Conținut principal ────────────────────────────────────────────────────────

if not search:
    # Ecran de bun venit
    st.title("🌤️ Bine ai venit!")
    st.info(
        "Introdu numele unui oraș în bara laterală și apasă **🔍 Caută** "
        "pentru a vedea vremea curentă și prognoza.",
        icon="👈",
    )

    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("🌡️ Temperatură", "—")
    with col2:
        st.metric("💧 Umiditate", "—")
    with col3:
        st.metric("💨 Vânt", "—")

else:
    # ── Căutare și afișare rezultate ──────────────────────────────────────────
    try:
        # 1. Geocodare
        with st.spinner(f"Se cauta coordonatele pentru '{city}'..."):
            location = get_coordinates(city)

        # 2. Date meteo
        with st.spinner("Se preiau datele meteo..."):
            weather = get_weather(location["lat"], location["lon"], days)

        current = weather["current"]
        daily   = weather["daily"]

        # 3. Descriere cod WMO
        weather_desc = describe_weather(current["weather_code"])

        # ── Header ────────────────────────────────────────────────────────────
        st.title(f"📍 {location['name']}, {location['country']}")
        st.subheader(weather_desc)

        # ── 4 carduri metrice ─────────────────────────────────────────────────
        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric(
                label="🌡️ Temperatură",
                value=f"{current['temperature']:.1f} °C",
            )
        with col2:
            st.metric(
                label="🤔 Se simte ca",
                value=f"{current['feels_like']:.1f} °C",
                delta=f"{current['feels_like'] - current['temperature']:.1f} °C",
                delta_color="off",
            )
        with col3:
            st.metric(
                label="💧 Umiditate",
                value=f"{current['humidity']} %",
            )
        with col4:
            st.metric(
                label="💨 Vânt",
                value=f"{current['wind_speed']:.1f} km/h",
            )

        # ── Banner recomandare îmbrăcăminte ───────────────────────────────────
        rain_today = (
            daily["rain_probability"].iloc[0]
            if not daily["rain_probability"].empty
            else 0
        )
        rain_today = rain_today if rain_today is not None else 0

        tip = clothing_tip(
            temp=current["temperature"],
            rain_chance=float(rain_today),
            wind=current["wind_speed"],
        )
        st.info(f"👕 **Recomandare vestimentară:** {tip}")

        st.divider()

        # ── Grafice pe 2 coloane ──────────────────────────────────────────────
        gc1, gc2 = st.columns(2)

        with gc1:
            fig_temp = plot_temperature_forecast(daily)
            st.plotly_chart(fig_temp, use_container_width=True)

        with gc2:
            fig_rain = plot_rain_probability(daily)
            st.plotly_chart(fig_rain, use_container_width=True)

        # ── Tabel detalii prognoză (bonus) ────────────────────────────────────
        with st.expander("📋 Vezi tabelul complet al prognozei"):
            from charts import _relative_day_labels  # refolosim helper-ul

            display_df = daily.copy()
            display_df.insert(0, "Ziua", _relative_day_labels(daily["time"]))
            display_df = display_df.rename(columns={
                "time":             "Dată",
                "temp_max":         "Max (°C)",
                "temp_min":         "Min (°C)",
                "rain_probability": "Ploaie (%)",
            })
            st.dataframe(
                display_df,
                use_container_width=True,
                hide_index=True,
            )

    except ValueError as exc:
        st.error(f"❌ Orașul nu a fost găsit. Verificați numele și încercați din nou.\n\nDetaliu: {exc}")

    except (ConnectionError, Exception) as exc:
        # ConnectionError ridicat de weather_api sau orice altă excepție de rețea
        err_msg = str(exc)
        if "conexiune" in err_msg.lower() or "connect" in err_msg.lower():
            st.error(f"⚠️ Problemă de conexiune. Verificați internetul și încercați din nou.\n\nDetaliu: {exc}")
        else:
            st.error(f"⚠️ A apărut o eroare neașteptată: {exc}")
