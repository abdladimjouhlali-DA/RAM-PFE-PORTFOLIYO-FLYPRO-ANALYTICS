"""FlyPro Analytics — Multipage Streamlit entrypoint (st.navigation)."""

from __future__ import annotations

import streamlit as st

st.set_page_config(
    page_icon=":material/flight_takeoff:",
    layout="wide",
    initial_sidebar_state="expanded",
)

overview_page = st.Page(
    "app_pages/overview.py",
    title="Vue d'ensemble",
    icon=":material/dashboard:",
    default=True,
)
map_page = st.Page(
    "app_pages/map_virtual.py",
    title="MapVirtual 3D",
    icon=":material/view_in_ar:",
)
auth_page = st.Page(
    "app_pages/facial_auth_demo.py",
    title="Badge & Reconnaissance",
    icon=":material/face_retouching_natural:",
)
anomalies_page = st.Page(
    "app_pages/anomalies.py",
    title="Détection d'anomalies",
    icon=":material/warning:",
)
reports_page = st.Page(
    "app_pages/reports.py",
    title="Rapports journaliers",
    icon=":material/description:",
)

pg = st.navigation(
    {
        "Supervision": [overview_page, map_page],
        "Contrôle IA": [auth_page, anomalies_page],
        "Pilotage RH": [reports_page],
    }
)

with st.sidebar:
    st.space("small")
    st.markdown("### :material/flight_takeoff: FlyPro Analytics")
    st.caption(
        "Centre de supervision biométrique, détection d'anomalies et carte virtuelle 3D."
    )
    st.badge("Démo portfolio PFE", icon=":material/verified:", color="blue")
    st.space("small")
    st.caption(
        ":material/shield: Données **synthétiques et anonymisées** — aucune donnée confidentielle "
        "Royal Air Maroc."
    )
    st.caption(":material/code: Python • OpenCV • Scikit-learn • Plotly 3D")

pg.run()
