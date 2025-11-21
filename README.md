# Pocket PhysioLab

Proyecto base para trabajo con **ECG**, preprocesamiento, filtrado, obtención de métricas y un modelo **U-Net** para *denoising* de señal.

## 1. Objetivo del proyecto

Este workspace está pensado como un laboratorio ligero (**Pocket PhysioLab**) para:
- Cargar y organizar múltiples datasets de ECG (diferentes formatos, duraciones y fuentes).
- Realizar **preprocesamiento y filtrado** de bioseñales, principalmente ECG.
- Extraer **métricas y features ECG** (intervalos RR, HRV, morfología de ondas P-QRS-T, etc.).
- Implementar y experimentar con un modelo **U-Net 1D** para *denoising* de ECG.
- Dejar espacio para extender a otros modelos de deep learning si en el futuro es necesario.

El foco NO es un stack de deep learning muy grande, sino una base sólida para análisis y limpieza de ECG.

---

## 2. Estructura del proyecto

```bash
Pocket_PhysioLab/
├─ setup/
│  ├─ init_project.sh       # Setup en Linux/Mac
│  ├─ init_project.bat      # Setup en Windows
├─ src/
│  ├─ models/               # Modelos (U-Net 1D, CNN, Transformer, etc.)
│  ├─ utils/                # Funciones reutilizables (IO, filtros, métricas)
├─ data/                    # Carpeta vacía para los datos
├─ notebooks/
│  ├─ 00_inicio.ipynb       # Notebook base de arranque
├─ environment.yml          # Entorno conda mínimo (core científico)
├─ requirements.txt         # Librerías adicionales via pip
├─ README.md                # Este archivo
```

### 2.1. Sugerencia de organización interna de `data/`

La carpeta `data/` se deja vacía para que puedas organizarla como prefieras. Una estructura recomendada para múltiples datasets ECG es:

```bash
data/
├─ raw/                     # Datos originales, sin modificar
│  ├─ <dataset_1>/
│  │  ├─ records/           # Señales ECG crudas (ej. .dat, .hea, .edf, .ishne)
│  │  ├─ metadata/          # Archivos de anotaciones, labels, info clínica
│  ├─ <dataset_2>/
│  │  ├─ records/
│  │  ├─ metadata/
├─ interim/                 # Datos intermedios (sincronizados, recortados, alineados)
├─ processed/               # Señales ya filtradas y normalizadas (listas para modelos)
├─ features/                # Métricas derivadas (RR, HRV, etc.) en .csv / .parquet
├─ external/                # Datos externos de terceros (ej. modelos pre-entrenados)
└─ reports/                 # Resultados, figuras, tablas, reportes
```

**Recomendación:** crea un pequeño archivo `README.md` dentro de cada subcarpeta crítica (`raw/`, `processed/`, `features/`) para documentar qué contiene y en qué formato.

---

## 3. Entorno e instalación

### 3.1. Crear el entorno conda

```bash
cd Pocket_PhysioLab
conda env create -f environment.yml
conda activate Pocket_PhysioLab
```

El archivo `environment.yml` instala únicamente:
- Python (>=3.10)
- pip
- numpy
- scipy
- astropy
- opencv

Todas las demás librerías se instalan con `pip` usando `requirements.txt`.

### 3.2. Instalar dependencias pip

```bash
pip install -r requirements.txt
```

Librerías clave incluidas:
- **torch, torchvision, torchaudio**: soporte básico de deep learning en PyTorch.
- **scikit-learn**: modelos clásicos y utilidades de ML.
- **pandas, matplotlib, jupyter, ipykernel**: análisis, visualización y notebooks.
- **ishneholterlib**: soporte para archivos Holter en formato ISHNE.
- **wfdb**: carga de registros de PhysioNet y formatos relacionados.
- **neurokit2, biosppy**: herramientas de alto nivel para procesamiento de ECG y otras bioseñales.
- **pyEDFlib**: lectura de archivos EDF/EDF+.
- **h5py, tqdm, pyyaml**: utilidades para IO, progreso y configuración.

### 3.3. Registro del kernel para Jupyter

Si no usas los scripts de `setup/`, puedes hacer esto manualmente:

```bash
python -m ipykernel install --user --name "Pocket_PhysioLab" --display-name "Pocket PhysioLab (conda)"
```

---

## 4. Uso de los notebooks

Para arrancar el notebook base:

```bash
cd Pocket_PhysioLab
conda activate Pocket_PhysioLab
jupyter lab  # o jupyter notebook
```

Luego abre `notebooks/00_inicio.ipynb`.

En ese notebook encontrarás:
- Prueba de imports.
- Plantilla para cargar datos ECG desde `data/`.
- Ejemplo de estructura para U-Net 1D (denoising).
- Plantilla para un modelo tipo Transformer 1D.
- Pasos sugeridos para preprocesamiento, entrenamiento y evaluación.

---

## 5. Flujo típico para trabajo con bioseñales (ECG)

Un pipeline razonable para este proyecto podría ser:

1. **Ingesta de datos**
   - Colocar archivos originales en `data/raw/<dataset_name>/records/`.
   - Guardar anotaciones en `data/raw/<dataset_name>/metadata/`.
   - Usar:
     - `ishneholterlib` para Holter ISHNE.
     - `wfdb` para datasets PhysioNet u otros en ese formato.
     - `pyEDFlib` para EDF/EDF+.
   - Implementar funciones de carga en `src/utils/io.py` (lectura + normalización de formato).

2. **Preprocesamiento**
   - Filtros típicos para ECG:
     - Filtro pasa banda (ej. 0.5–40 Hz) para eliminar deriva de línea base y ruido de alta frecuencia.
     - Notch (50/60 Hz) para eliminar interferencia de red eléctrica.
     - Detección y corrección de artefactos (movimiento, pérdida de contacto).
   - Normalización (z-score o min-max) por registro o por paciente.
   - Guardar señales preprocesadas en `data/processed/`.

3. **Segmentación y preparación para modelos**
   - Dividir la señal en ventanas fijas (ej. 5–10 s) con solapamiento opcional.
   - Crear pares:
     - `x_noisy` → señal con ruido.
     - `x_clean` → versión de referencia (para entrenamiento de U-Net).
   - Serializar en formatos eficientes (`.npz`, `.h5`, `.parquet`, etc.).

4. **Entrenamiento de U-Net 1D para denoising**
   - Implementar la arquitectura en `src/models/unet_1d.py`.
   - Crear datasets y dataloaders en `src/utils/datasets.py`.
   - Entrenar desde el notebook o desde scripts adicionales en `src/`.

5. **Extracción de métricas ECG**
   - Uso de `neurokit2` o `biosppy` para:
     - Detección de picos R.
     - Cálculo de intervalos RR.
     - Métricas de HRV (dominio temporal, frecuencia, no lineal).
   - Exportar resultados a `data/features/` (por ejemplo `.csv` con un registro por ventana/paciente).

6. **Evaluación y visualización**
   - Comparar señal original vs denoised.
   - Gráficos de:
     - Waveforms antes/después.
     - Espectros de potencia.
     - Distribuciones de RR y métricas HRV.
   - Guardar figuras y reportes en `data/reports/`.

---

## 6. Guía para extender la estructura

Algunas extensiones naturales:

- **Nuevos modelos**  
  Añadir archivos en `src/models/`, por ejemplo:
  - `unet_1d.py`
  - `transformer_ecg.py`
  - `cnn_classifier.py`

- **Más utilidades de señal**
  - `src/utils/filters.py`: filtros FIR/IIR, notch, wavelet, etc.
  - `src/utils/metrics.py`: métricas específicas de ECG y HRV.
  - `src/utils/visualization.py`: funciones de plotting estándar.

- **Scripts de entrenamiento**
  - `src/train_unet_denoising.py`
  - `src/train_classifier.py`

- **Organización avanzada de configuraciones**
  - Archivos `.yaml` en una carpeta `configs/` (a crear) para manejar parámetros de datasets, modelos y entrenamientos.

---

## 7. Próximos pasos sugeridos

1. Crear la estructura de subcarpetas dentro de `data/` siguiendo la organización sugerida.
2. Implementar los módulos de `src/utils/` para:
   - Carga de datos (`io.py`).
   - Preprocesamiento y filtros (`filters.py`).
   - Cálculo de métricas (`metrics.py`).
3. Implementar U-Net 1D para denoising en `src/models/unet_1d.py`.
4. Usar el notebook `00_inicio.ipynb` como plantilla para tus primeros experimentos con uno de tus datasets de ECG.
---

## 8. Interfaces con Streamlit

Este proyecto incluye una estructura base para desarrollar **interfaces interactivas** con [Streamlit](https://streamlit.io/).

La carpeta recomendada para este tipo de apps es:

```bash
Pocket_PhysioLab/
├─ apps/
│  ├─ streamlit/
│  │  ├─ __init__.py
│  │  ├─ app_ecg_lab.py   # Interfaz inicial para exploración y denoising de ECG
```

La app `app_ecg_lab.py` está pensada como un **laboratorio visual** para:
- Subir o conectar registros ECG desde `data/raw/`.
- Visualizar waveforms y resultados de preprocesamiento.
- Mostrar métricas básicas (RR, HRV, etc.).
- Integrar un flujo de *denoising* con U-Net 1D (cuando el modelo esté implementado).

### 8.1. Ejecutar la app de Streamlit

Desde la raíz del proyecto:

```bash
cd Pocket_PhysioLab
conda activate Pocket_PhysioLab
streamlit run apps/streamlit/app_ecg_lab.py
```

Ajusta el nombre del entorno si lo cambiaste.

### 8.2. Integración con el código de `src/`

La idea es que la lógica pesada no viva dentro de los scripts de Streamlit, sino en módulos reutilizables:

- `src/utils/io.py` → funciones para cargar ECG (ISHNE, WFDB, EDF, etc.).  
- `src/utils/filters.py` → filtros pasa banda, notch, normalización, etc.  
- `src/utils/metrics.py` → detección de picos R, RR, HRV y otras métricas.  
- `src/models/unet_1d.py` → implementación de U-Net 1D para denoising.  

Desde la app de Streamlit solo importas y orquestas:
```python
from src.utils.io import load_wfdb_record
from src.utils.filters import bandpass_filter
from src.utils.metrics import compute_rr_hrv
from src.models.unet_1d import UNet1D
```

Esto mantiene la app limpia y facilita reutilizar el código en notebooks o scripts de entrenamiento.

### 8.3. Ideas para extender la interfaz

- Explorador de datasets: lista de registros disponibles en `data/raw/<dataset>/records/`.
- Selección de paciente / registro y vista comparativa: señal original vs denoised.
- Panel de métricas con tablas y gráficos de HRV (tiempo/frecuencia).
- Herramientas de etiquetado rápido (por ejemplo, marcar episodios de arritmia).


