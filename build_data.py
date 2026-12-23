"""Adapter UI saja: menyalin data dan output notebook yang sudah tersimpan.
Tidak menjalankan atau mengubah kode analisis, dataset, maupun notebook.
"""
import base64, io, json, hashlib
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parent
RESEARCH = ROOT / "research"
WEB = ROOT / "web"
NOTEBOOK, = RESEARCH.glob("*.ipynb")
DATA = RESEARCH / "Dataset_Gabungan_38_Provinsi_2025.xlsx"
book = json.loads(NOTEBOOK.read_text(encoding="utf-8"))
df = pd.read_excel(DATA, sheet_name="Data")
def table(cell):
    for output in book["cells"][cell]["outputs"]:
        html = output.get("data", {}).get("text/html")
        if html:
            frame = pd.read_html(io.StringIO("".join(html)))[0]
            if isinstance(frame.columns, pd.MultiIndex):
                frame.columns = [c[1] if str(c[0]).startswith("Unnamed") else c[0] for c in frame.columns]
            frame.columns = ["Variabel" if str(c).startswith("Unnamed") else str(c) for c in frame.columns]
            if cell == 31:
                frame = frame.iloc[:, 1:]
            return json.loads(frame.to_json(orient="records", force_ascii=False))
    raise ValueError(f"Tabel output cell {cell} belum tersedia; jalankan notebook asli dan simpan output.")
def stream(cell):
    return "\n".join("".join(o.get("text", [])) for o in book["cells"][cell]["outputs"] if o.get("output_type") == "stream")
def figure(cell, name):
    for output in book["cells"][cell]["outputs"]:
        img = output.get("data", {}).get("image/png")
        if img:
            path = WEB / "assets" / (name + ".png")
            path.write_bytes(base64.b64decode("".join(img)))
            return "assets/" + path.name
    raise ValueError(f"Gambar output cell {cell} belum tersedia.")
payload = {
    "rows": json.loads(df.to_json(orient="records", force_ascii=False)),
    "tables": {key: table(cell) for key,cell in {"descriptive":13,"correlation":29,"vif":31,"ols":36,"stepwise":45,"ridge":52,"sensitivity":61,"evaluation":68}.items()},
    "streams": {key: stream(cell) for key,cell in {"extremes":15,"outliers":24,"ols":34,"step_path":43,"stepwise":45,"lambda":50,"ridge":52,"diagnostic":59,"sensitivity":61,"stability":70}.items()},
    "figures": {key: figure(cell,key) for key,cell in {"histogram":20,"boxplot":22,"heatmap":27,"ridge_path":54,"loocv":72}.items()},
    "source": {"notebook":NOTEBOOK.name,"dataset":DATA.name,"notebook_sha256":hashlib.sha256(NOTEBOOK.read_bytes()).hexdigest(),"dataset_sha256":hashlib.sha256(DATA.read_bytes()).hexdigest(),"type":"Output tersimpan notebook; bukan pelatihan baru"}
}
assert df.shape == (38,11) and not df.isna().any().any()
(WEB/"data.js").write_text("window.PUANARA_DATA = "+json.dumps(payload,ensure_ascii=False,allow_nan=False)+";\n",encoding="utf-8")
print("Disalin:",len(payload["rows"]),"provinsi,",len(payload["tables"]),"tabel,",len(payload["figures"]),"grafik.")
