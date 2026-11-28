"""PadiLens — dashboard Streamlit.

Jalankan:  streamlit run app.py
"""
import os

os.environ.setdefault("KMP_DUPLICATE_LIB_OK", "TRUE")

import streamlit as st

_ICON = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "favicon.png")
st.set_page_config(page_title="PadiLens", page_icon=_ICON if os.path.exists(_ICON) else None,
                   layout="wide", initial_sidebar_state="auto")

from core.config import APP_NAME, TAGLINE  # noqa: E402
from core.theme import inject_css, inject_nav_css, logo  # noqa: E402
from views import (p1_overview, p2_deteksi, p3_eksplorasi, p4_statistika, p5_representasi,  # noqa: E402
                   p6_evaluasi, p7_robustness, p8_metodologi)

inject_css()
inject_nav_css()

ICON_TXT = {"overview": "space_dashboard", "deteksi": "center_focus_strong", "eksplorasi": "photo_library", "statistika": "functions",
            "representasi": "hub", "evaluasi": "leaderboard", "robustness": "shield", "metodologi": "menu_book"}

PAGES = {
    "Ringkasan": [
        st.Page(p1_overview.render, title="01  Overview", icon=":material/space_dashboard:", url_path="overview", default=True),
        st.Page(p2_deteksi.render, title="02  Deteksi Penyakit", icon=":material/center_focus_strong:", url_path="deteksi"),
    ],
    "Penelitian": [
        st.Page(p3_eksplorasi.render, title="03  Eksplorasi Data", icon=":material/photo_library:", url_path="eksplorasi"),
        st.Page(p4_statistika.render, title="04  Analisis Statistika", icon=":material/functions:", url_path="statistika"),
        st.Page(p5_representasi.render, title="05  Representasi Fitur", icon=":material/hub:", url_path="representasi"),
        st.Page(p6_evaluasi.render, title="06  Evaluasi Model", icon=":material/leaderboard:", url_path="evaluasi"),
        st.Page(p7_robustness.render, title="07  Robustness & Uncertainty", icon=":material/shield:", url_path="robustness"),
        st.Page(p8_metodologi.render, title="08  Metodologi", icon=":material/menu_book:", url_path="metodologi"),
    ],
}

from core import config as _cfg  # noqa: E402
_cfg.PAGES_REG.update({p.url_path or "overview": p for grp in PAGES.values() for p in grp})
PAGES["Ringkasan"][0]._padilens_key = "overview"

nav = st.navigation([p for grp in PAGES.values() for p in grp], position="hidden")

with st.sidebar:
    st.markdown(f'<div class="pl-brand">{logo()}<div><div class="n">{APP_NAME}</div><div class="t">{TAGLINE}</div></div></div>',
                unsafe_allow_html=True)
    for grp, pages in PAGES.items():
        st.markdown(f'<div class="pl-navgrp">{grp}</div>', unsafe_allow_html=True)
        for p in pages:
            if p.title == nav.title:
                st.markdown(f'<div class="pl-navactive"><span class="ic">{ICON_TXT[getattr(p, "_padilens_key", None) or p.url_path]}</span>{p.title}</div>', unsafe_allow_html=True)
            else:
                st.page_link(p, label=p.title, icon=p.icon)
    st.markdown('<div class="pl-side-foot"><b>Marsella Amelia</b> — 6003252004<br>Magister Statistika, Institut Teknologi Sepuluh Nopember<br>'
                'EAS Analisis Data Lanjut</div>', unsafe_allow_html=True)

nav.run()
