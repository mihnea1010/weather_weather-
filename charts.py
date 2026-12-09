# ============================================================
# charts.py — Developer 2: Plotly charts & clothing recommendations
# pip install pandas plotly
# ============================================================

import pandas as pd
import plotly.graph_objects as go


# ── Helpers ──────────────────────────────────────────────────────────────────

def _relative_day_labels(dates: pd.Series) -> list[str]:
    """
    Convertește o serie de date ISO în etichete de zile relative:
      index 0 → "Azi"
      index 1 → "Mâine"
      index 2 → "Poimâine"
      index 3+ → "+N zile"
    """
    labels = []
    for i in range(len(dates)):
        if i == 0:
            labels.append("Azi")
        elif i == 1:
            labels.append("Mâine")
        elif i == 2:
            labels.append("Poimâine")
        else:
            labels.append(f"+{i} zile")
    return labels


def _base_layout(title: str) -> dict:
    """Layout comun pentru toate graficele."""
    return dict(
        title=dict(text=title, font=dict(size=18)),
        plot_bgcolor="rgba(0,0,0,0)",
        paper_bgcolor="rgba(0,0,0,0)",
        font=dict(size=13),
        margin=dict(l=40, r=20, t=50, b=40),
        hovermode="x unified",
    )


# ── Grafice ───────────────────────────────────────────────────────────────────

def plot_temperature_forecast(daily_data: pd.DataFrame) -> go.Figure:
    """
    Grafic de linii Plotly cu temperatura maximă și minimă pe zile.

    Args:
        daily_data: DataFrame cu coloanele time, temp_max, temp_min

    Returns:
        plotly.graph_objects.Figure
    """
    labels = _relative_day_labels(daily_data["time"])

    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=labels,
        y=daily_data["temp_max"],
        name="Temp. max",
        mode="lines+markers",
        line=dict(color="#FF6B35", width=3),
        marker=dict(size=8, symbol="circle"),
        hovertemplate="%{y:.1f}°C<extra>Maxim</extra>",
    ))

    fig.add_trace(go.Scatter(
        x=labels,
        y=daily_data["temp_min"],
        name="Temp. min",
        mode="lines+markers",
        line=dict(color="#4ECDC4", width=3),
        marker=dict(size=8, symbol="circle"),
        hovertemplate="%{y:.1f}°C<extra>Minim</extra>",
    ))

    layout = _base_layout("🌡️ Prognoză temperaturi")
    layout.update(
        yaxis=dict(title="Temperatură (°C)", gridcolor="rgba(128,128,128,0.2)"),
        xaxis=dict(title="Ziua", gridcolor="rgba(128,128,128,0.2)"),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
    )
    fig.update_layout(**layout)

    return fig


def plot_rain_probability(daily_data: pd.DataFrame) -> go.Figure:
    """
    Grafic cu bare Plotly pentru șansele maxime de precipitații (%).

    Args:
        daily_data: DataFrame cu coloanele time, rain_probability

    Returns:
        plotly.graph_objects.Figure
    """
    labels = _relative_day_labels(daily_data["time"])

    # Colorează barele: verde < 30%, galben 30-60%, albastru > 60%
    colors = []
    for val in daily_data["rain_probability"]:
        if val is None or pd.isna(val):
            colors.append("#90CAF9")
        elif val < 30:
            colors.append("#A5D6A7")   # verde deschis
        elif val < 60:
            colors.append("#FFE082")   # galben
        else:
            colors.append("#42A5F5")   # albastru

    fig = go.Figure()

    fig.add_trace(go.Bar(
        x=labels,
        y=daily_data["rain_probability"].fillna(0),
        name="Șanse ploaie",
        marker=dict(color=colors, line=dict(width=0)),
        hovertemplate="%{y:.0f}%<extra>Precipitații</extra>",
    ))

    # Linie de referință la 50%
    fig.add_hline(
        y=50,
        line_dash="dash",
        line_color="rgba(255,100,100,0.6)",
        annotation_text="50% — ia umbrela",
        annotation_position="top right",
        annotation_font=dict(size=11, color="rgba(220,80,80,0.9)"),
    )

    layout = _base_layout("🌧️ Șanse precipitații (%)")
    layout.update(
        yaxis=dict(
            title="Probabilitate (%)",
            range=[0, 100],
            gridcolor="rgba(128,128,128,0.2)",
        ),
        xaxis=dict(title="Ziua", gridcolor="rgba(128,128,128,0.2)"),
        showlegend=False,
    )
    fig.update_layout(**layout)

    return fig


# ── Recomandare îmbrăcăminte ─────────────────────────────────────────────────

def clothing_tip(temp: float, rain_chance: float, wind: float = 0.0) -> str:
    """
    Returnează o recomandare detaliată de îmbrăcăminte în română.

    Args:
        temp:        temperatura curentă în °C
        rain_chance: șansa de precipitații (0–100)
        wind:        viteza vântului în km/h (opțional, implicit 0)

    Returns:
        String cu recomandarea completă
    """
    # Nivelul termic
    if temp < -10:
        tip = (
            "🥶 Ger extrem! Îmbracă-te în straturi groase: lenjerie termică, "
            "pulover gros, geacă de puf, căciulă, fular și mănuși impermeabile."
        )
    elif temp < 0:
        tip = (
            "🧊 Ger! Poartă o geacă de iarnă călduroasă, căciulă, fular "
            "și mănuși. Protejează-ți și urechile."
        )
    elif temp < 10:
        tip = (
            "🧥 Frig afară. O geacă groasă sau o haină de toamnă/iarnă "
            "este esențială. Adaugă un pulover dacă stai mai mult afară."
        )
    elif temp < 15:
        tip = (
            "🍂 Răcoros. O jachetă sau un pulover mai gros ar fi binevenite. "
            "Poți lua ceva cu tine în caz că se răcorește seara."
        )
    elif temp < 22:
        tip = (
            "😊 Vreme plăcută. Un strat ușor — o cămașă mai groasă, un "
            "cardigan sau o jachetă subțire — este suficient."
        )
    elif temp < 30:
        tip = (
            "☀️ Cald! Îmbrăcăminte ușoară și comodă: tricou, pantaloni "
            "subțiri sau rochie. Nu uita de protecție solară."
        )
    else:
        tip = (
            "🌡️ Caniculă! Poartă haine cât mai ușoare și deschise la culoare. "
            "Hidratează-te frecvent și evită expunerea la soare în orele de vârf."
        )

    # Vânt puternic
    if wind >= 40:
        tip += " 💨 Vânt puternic — evită hainele largi sau ușoare care se prind în vânt."

    # Umbrelă
    if rain_chance >= 50:
        tip += " ☂️ Nu uita umbrela — șansele de ploaie sunt semnificative!"

    return tip
