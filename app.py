"""Puanara versi Streamlit.

Tampilan website (folder web/) dipasang di dalam Streamlit. File di web/ tidak diubah;
app.py hanya menggabungkannya menjadi satu halaman lalu menampilkannya.
Jalankan: streamlit run app.py
"""
import base64
import json
from pathlib import Path

import streamlit as st

WEB = Path(__file__).resolve().parent / "web"

# Perbaikan kecil yang hanya diperlukan saat halaman berada di dalam bingkai (iframe).
PENYESUAIAN = """
document.addEventListener('click', function (ev) {
  var a = ev.target.closest('a[href]');
  if (!a) return;
  var tujuan = a.getAttribute('href');
  if (tujuan.charAt(0) === '#') {              // menu: pindah halaman di dalam bingkai
    ev.preventDefault();
    location.hash = tujuan;
  } else if (tujuan.indexOf('MAP-CREDITS') > -1) {  // kredit peta: tampilkan di halaman
    ev.preventDefault();
    var p = a.parentElement;
    if (p.nextElementSibling && p.nextElementSibling.id === 'kredit') {
      p.nextElementSibling.remove();
      return;
    }
    var kotak = document.createElement('pre');
    kotak.id = 'kredit';
    kotak.className = 'raw';
    kotak.textContent = window.KREDIT_PETA;
    p.after(kotak);
  }
});
"""


def baca(nama):
    return (WEB / nama).read_text(encoding="utf-8")


@st.cache_data
def rakit_halaman():
    """Menggabungkan HTML, CSS, JavaScript, dan gambar menjadi satu teks HTML."""
    html = baca("index.html")
    html = html.replace('<link rel="stylesheet" href="style.css">',
                        "<style>" + baca("style.css") + "</style>")

    kredit = "window.KREDIT_PETA = " + json.dumps(baca("assets/MAP-CREDITS.txt")) + ";"
    html = html.replace("</head>", "<script>" + kredit + PENYESUAIAN + "</script></head>")

    for nama in ["data.js", "map-data.js", "map.js", "app.js"]:
        kode = baca(nama).replace("</script", "<\\/script")
        html = html.replace('<script src="' + nama + '"></script>',
                            "<script>" + kode + "</script>")

    # Gambar diubah menjadi teks base64 karena bingkai tidak bisa membuka folder web/.
    for gambar in (WEB / "assets").glob("*.png"):
        isi = base64.b64encode(gambar.read_bytes()).decode()
        html = html.replace("assets/" + gambar.name, "data:image/png;base64," + isi)
    return html


st.set_page_config(page_title="Puanara · Riset Indonesia", page_icon="🎀", layout="wide")

# Menghilangkan jarak bawaan Streamlit supaya website memenuhi layar.
st.markdown(
    """
    <style>
    header[data-testid="stHeader"], footer {display: none;}
    .block-container, [data-testid="stMainBlockContainer"] {padding: 0; max-width: 100%;}
    [data-testid="stVerticalBlock"] {gap: 0;}
    [data-testid="stElementContainer"]:has(style) {display: none;}
    iframe {height: 100vh !important; width: 100%; border: 0; display: block;}
    </style>
    """,
    unsafe_allow_html=True,
)

st.iframe(rakit_halaman(), height=800)
