#!/bin/bash
# Script para partilhar dashboard com colega

echo "=== PARTILHAR DASHBOARD SCOUTING ==="

# Abre o dashboard no browser
echo "A abrir dashboard em http://localhost:8501"
open http://localhost:8501

echo ""
echo "PASSOS PARA PARTILHAR COM O COLEGA:"
echo "1. O teu colega deve aceder ao mesmo URL"
echo "2. Ou partilha a pasta com todos os ficheiros"
echo "3. Para partilha remota, usa o comando:"
echo "   python3 -m streamlit run app.py --server.port=8501 --server.enableCORS false"
echo ""
echo "PARA PARTILHA REMOTA (na mesma rede):"
echo "   O colega acede a: http://TUO_IP:8501"

# Mostrar IP local
echo ""
echo "O teu IP local:"
hostname -I