# -*- coding: utf-8 -*-
"""Stay Predict — dashboard Streamlit Kelompok 9 (Pengantar Sains Data STA1381, IPB University).

Dashboard ditampilkan PERSIS seperti file HTML: seluruh halaman (sidebar navy, topbar,
7 halaman lengkap dengan chart & filter interaktif) di-embed UTUH sebagai satu komponen
HTML — FULL_HTML dari dashboard_assets.py — bukan dirakit ulang dari widget Streamlit,
sehingga tampilannya 100% identik dengan dashboard_staypredict_final.html.

Mengedit isi/tampilan: ubah FULL_HTML di dashboard_assets.py (cari teks dengan Ctrl+F),
lalu jalankan ulang aplikasi ini. Tidak ada bagian tampilan yang dirakit di app.py.

Jalankan:
    streamlit run app.py
"""
import streamlit as st
import streamlit.components.v1 as components

from dashboard_assets import FULL_HTML

st.set_page_config(page_title="Stay Predict · Dashboard Penginapan", page_icon="🏠",
                   layout="wide", initial_sidebar_state="collapsed")

# ── kerangka Streamlit disembunyikan seluruhnya; iframe mengisi layar ──
# Scroll terjadi DI DALAM dashboard (persis seperti membuka file HTML langsung di browser).
st.markdown(
    """
    <style>
      header[data-testid="stHeader"], footer[data-testid="stFooter"],
      [data-testid="stSidebar"], [data-testid="stSidebarCollapsedControl"],
      [data-testid="stToolbar"], [data-testid="stDecoration"],
      [data-testid="stStatusWidget"], [data-testid="stBottom"],
      [data-testid="stBottomBlockContainer"], .stMarkdown{display: none !important}

      [data-testid="stAppViewContainer"], [data-testid="stAppViewBlockContainer"],
      section[data-testid="stMain"], section[data-testid="stMain"] > div,
      [data-testid="stMainBlockContainer"], .block-container,
      [data-testid="stVerticalBlock"], [data-testid="element-container"]{
        background: #F6FAFF !important; padding: 0 !important; margin: 0 !important;
        max-width: none !important; gap: 0 !important}

      iframe[srcdoc], iframe[title="streamlitComponent"],
      div[data-testid="stIFrame"] iframe, div[data-testid="element-container"] iframe{
        height: 100vh !important; border: none !important; border-radius: 0 !important;
        background: #F6FAFF !important}
    </style>
    """,
    unsafe_allow_html=True)

# seluruh dashboard (sidebar + topbar + 7 halaman + JS) dalam satu iframe
components.html(FULL_HTML, height=900, scrolling=True)
