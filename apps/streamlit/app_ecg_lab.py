import os
from pathlib import Path

import numpy as np
import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt

# Opcional: si luego implementas estos módulos, podrás importarlos así:
# from src.utils.io import load_ishne_record, load_wfdb_record, load_edf_record
# from src.utils.filters import bandpass_filter, notch_filter
# from src.models.unet_1d import UNet1D

PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = PROJECT_ROOT / "data"

st.set_page_config(
    page_title="Pocket PhysioLab - ECG Lab",
    layout="wide",
)

st.title("📡 Pocket PhysioLab — ECG Streaming Lab")
st.write(
    """
    Interfaz base en **Streamlit** para explorar señales ECG, preprocesarlas y (opcionalmente)
    aplicar modelos de *denoising* como U-Net 1D.
    """
)

# Sidebar
st.sidebar.header("Configuración general")
dataset_name = st.sidebar.text_input("Nombre del dataset", value="demo_dataset")
record_id = st.sidebar.text_input("ID del registro / archivo", value="record_001")

st.sidebar.markdown("---")
st.sidebar.subheader("Opciones de preprocesamiento")
apply_bandpass = st.sidebar.checkbox("Filtro pasa banda (0.5–40 Hz)", value=True)
apply_notch = st.sidebar.checkbox("Filtro notch (50/60 Hz)", value=False)
apply_normalization = st.sidebar.checkbox("Normalización z-score", value=True)

st.sidebar.markdown("---")
use_unet = st.sidebar.checkbox("Aplicar modelo U-Net de denoising (demo)", value=False)

# Layout principal
col_left, col_right = st.columns([2, 1])

with col_left:
    st.subheader("Exploración de señal ECG")
    st.write("Aquí podrás cargar y visualizar registros desde `data/raw/<dataset>/records/`.")

    uploaded_file = st.file_uploader(
        "Sube un archivo ECG (placeholder para integración real con tus loaders)",
        type=["dat", "hea", "edf", "ishne", "txt", "csv"],
    )

    if uploaded_file is not None:
        # Placeholder: en la implementación real, deberías llamar a tus funciones de IO
        # y convertir la señal a un vector 1D (o multi-lead).
        st.info("Archivo recibido. Implementa aquí la lógica de lectura con tus utilidades en `src/utils/`.")

        # Ejemplo sintético para demo
        t = np.linspace(0, 10, 2000)
        signal = 0.5 * np.sin(2 * np.pi * 1.2 * t) + 0.05 * np.random.randn(len(t))

        fig, ax = plt.subplots()
        ax.plot(t, signal)
        ax.set_xlabel("Tiempo [s]")
        ax.set_ylabel("Amplitud (a.u.)")
        ax.set_title("ECG sintético de demostración")
        st.pyplot(fig)
    else:
        st.warning("Sube algún archivo ECG o conecta esta app a tu pipeline de carga.")

with col_right:
    st.subheader("Información y métricas básicas")
    st.write(
        """
        Aquí puedes mostrar, por ejemplo:
        - Duración del registro
        - Frecuencia de muestreo
        - Número de leads
        - Resultados de detección de picos R / RR
        - Métricas HRV
        """
    )

    st.info(
        "Integra aquí tus funciones de métricas desde `src/utils/metrics.py` "
        "y procesamiento con `neurokit2` / `biosppy`."
    )

    if use_unet:
        st.markdown("### U-Net 1D (demo)")
        st.write(
            "Cuando tengas implementado tu modelo en `src/models/unet_1d.py`, "
            "podrás cargar pesos entrenados y aplicar *denoising* desde esta interfaz."
        )
        st.code(
            """
            from src.models.unet_1d import UNet1D
            model = UNet1D(...)
            model.load_state_dict(torch.load("ruta_a_tus_pesos.pt"))
            model.eval()

            with torch.no_grad():
                denoised = model(torch.tensor(signal)[None, None, :])
            """,
            language="python",
        )

st.markdown("---")
st.caption(
    "Este es solo un esqueleto inicial. Extiéndelo según tus necesidades "
    "para exploración de datasets, etiquetado rápido, dashboards clínicos, etc."
)
