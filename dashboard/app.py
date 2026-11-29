"""PLIM dashboard (Streamlit). Reads only files produced by the pipeline; shows no fictitious values.

Run: plim dashboard start   (requires the `dashboard` extra)
"""

import json
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

ROOT = Path(__file__).resolve().parents[1]
st.set_page_config(page_title="PLIM Research Lab", layout="wide")
st.title("PLIM Research Lab")
st.caption("Datos auténticos (textos humanos). No hay generaciones de LLM en esta versión.")

manifest = ROOT / "datasets" / "manifests" / "documents.jsonl"
if manifest.exists():
    docs = pd.DataFrame(
        [json.loads(x) for x in manifest.read_text(encoding="utf-8").splitlines() if x.strip()]
    )
    st.header("Corpus y procedencia")
    st.dataframe(
        docs[
            [
                "document_id",
                "author_id",
                "title",
                "genre",
                "copyright_status",
                "processing_status",
                "word_count",
            ]
        ]
    )

feats = ROOT / "results" / "metrics" / "features_chunks.csv"
if feats.exists():
    df = pd.read_csv(feats)
    st.header("Rasgos por autor")
    num = [c for c in df.columns if c not in ("document_id", "author_id", "work_id", "genre", "chunk_index")]
    col = st.selectbox("Rasgo", num, index=num.index("sent_len_mean") if "sent_len_mean" in num else 0)
    st.plotly_chart(px.box(df, x="author_id", y=col, color="genre", points="all"), use_container_width=True)

attr = ROOT / "results" / "metrics" / "attribution_lounit_c1000.json"
if attr.exists():
    s = json.loads(attr.read_text(encoding="utf-8"))
    st.header("Atribución (exclusión de unidad; capítulos dependientes)")
    st.dataframe(
        pd.DataFrame(
            [
                {k: r[k] for k in ("view", "method", "balanced_accuracy", "macro_f1", "permutation_p")}
                for r in s["results"]
            ]
        )
    )
    best = max(s["results"], key=lambda r: r["balanced_accuracy"])
    st.plotly_chart(
        px.imshow(
            best["confusion"],
            x=best["labels"],
            y=best["labels"],
            text_auto=True,
            labels={"x": "predicho", "y": "real"},
        ),
        use_container_width=True,
    )
