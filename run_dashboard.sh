#!/bin/bash
# Script para executar o Scouting Dashboard

echo "🏀 Scouting Dashboard - Iniciando..."
echo ""

# Verifica se streamlit está instalado
if ! command -v streamlit &> /dev/null; then
    echo "⚠️  Streamlit não está instalado. A instalar..."
    pip3 install streamlit pandas plotly
fi

# Inicia o dashboard
echo "🚀 A abrir o dashboard em http://localhost:8501"
echo "🔁 Para parar: Carregue Ctrl+C"
echo ""

cd "$(dirname "$0")"
python3 -m streamlit run app.py