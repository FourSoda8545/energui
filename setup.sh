#!/bin/bash

#################################################
# Energui Installer
#################################################

set -e

echo
echo "========================================="
echo "         ENERGUI INSTALLER"
echo "========================================="
echo

if [[ $EUID -eq 0 ]]; then
    echo "No ejecutes este script como root."
    exit 1
fi

echo "[1/6] Actualizando paquetes..."

sudo apt update

echo
echo "[2/6] Instalando dependencias..."

sudo apt install -y \
python3 \
python3-pip \
python3-venv \
git \
lm-sensors \
cpufrequtils \
power-profiles-daemon \
tlp \
thermald

echo
echo "[3/6] Creando entorno virtual..."

python3 -m venv .venv

source .venv/bin/activate

echo
echo "[4/6] Actualizando pip..."

python -m pip install --upgrade pip

echo
echo "[5/6] Instalando librerías..."

pip install -r requirements.txt

echo
echo "[6/6] Detectando sensores..."

sudo sensors-detect --auto

echo
echo "========================================="
echo "Instalación completada."
echo
echo "Para iniciar:"
echo
echo "source .venv/bin/activate"
echo "python main.py"
echo
echo "========================================="
