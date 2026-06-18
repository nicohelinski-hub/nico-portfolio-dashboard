import streamlit as st

st.set_page_config(page_title="Nico Portfolio Dashboard")

st.title("📈 Nico Portfolio Dashboard")

investment = st.number_input(
    "Aktuelles Depot (€)",
    value=26000
)

rendite = st.slider(
    "Erwartete Rendite (%)",
    1,
    20,
    10
)

jahre = st.slider(
    "Anlagehorizont (Jahre)",
    1,
    40,
    30
)

endwert = investment * ((1 + rendite / 100) ** jahre)

st.metric(
    "Prognostizierter Endwert",
    f"{endwert:,.0f} €"
)

st.write(
    f"Bei {rendite}% Rendite über {jahre} Jahre "
    f"würden aus {investment:,.0f} € ungefähr "
    f"{endwert:,.0f} € werden."
)
