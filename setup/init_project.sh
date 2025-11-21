#!/usr/bin/env bash
set -e

ENV_NAME="Pocket_PhysioLab"

echo ">>> Inicializando proyecto Pocket PhysioLab"
echo ">>> Creando entorno conda: $ENV_NAME"

if command -v conda >/dev/null 2>&1; then
    eval "$(conda shell.bash hook)"
else
    echo "No se encontró 'conda' en el PATH. Asegúrate de tener Anaconda o Miniconda instalado."
    exit 1
fi

conda env create -f environment.yml || {
    echo "El entorno ya existe o hubo un problema al crearlo. Intentando actualizar dependencias..."
    conda env update -f environment.yml --prune
}

conda activate "$ENV_NAME"

echo ">>> Instalando dependencias pip desde requirements.txt"
pip install -r requirements.txt

echo ">>> Registrando kernel de ipykernel para Jupyter"
python -m ipykernel install --user --name "$ENV_NAME" --display-name "Pocket PhysioLab (conda)"

echo ">>> Setup completado. Para comenzar:"
echo "conda activate $ENV_NAME"
echo "jupyter lab
