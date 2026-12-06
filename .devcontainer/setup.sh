
#!/usr/bin/env bash

set -e

cd "$(dirname "$0")/.."

echo "Atualizando pacotes do Linux..."

sudo apt-get update

echo "Instalando dependencias graficas do Qt..."

sudo apt-get install -y \
    libxcb-cursor0 \
    libxcb-xinerama0 \
    libxcb-xinput0 \
    libxcb-icccm4 \
    libxcb-image0 \
    libxcb-keysyms1 \
    libxcb-render-util0 \
    libxcb-shape0 \
    libxcb-xfixes0 \
    libxcb-randr0 \
    libxcb-sync1 \
    libxcb-xkb1 \
    libxkbcommon-x11-0 \
    libx11-xcb1 \
    libgl1 \
    libegl1 \
    libdbus-1-3 \
    x11-utils

echo "Instalando dependencias do Python..."

python -m pip install -r requirements.txt

echo "======================================"
echo " Ambiente configurado com sucesso!"
echo " Execute: python main.py"
echo " Abra a porta 6080 para visualizar."
echo "======================================"
