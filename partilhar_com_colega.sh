#!/bin/bash

echo "📦 A preparar pacote de partilha do Scouting Pro..."

# Nome do ficheiro zip de saída
ZIP_NAME="scouting_project_completo.zip"

# Ir para a pasta pai se necessário ou empacotar a pasta atual
if [ -d "desporto_scouting_dashboard" ]; then
    TARGET="desporto_scouting_dashboard"
else
    TARGET="."
fi

# Remover zip anterior se existir
if [ -f "../$ZIP_NAME" ]; then
    rm "../$ZIP_NAME"
fi
if [ -f "$ZIP_NAME" ]; then
    rm "$ZIP_NAME"
fi

# Criar zip
zip -r "$ZIP_NAME" . \
    -x "*.DS_Store" \
    -x "__MACOSX/*" \
    -x "*.zip" \
    -x "*.sh"

if [ $? -eq 0 ]; then
    echo ""
    echo "✅ Sucesso! O pacote foi criado: $ZIP_NAME"
    echo "--------------------------------------------------"
    echo "Podes enviar este ficheiro ('$ZIP_NAME') ao teu colega por:"
    echo "  • AirDrop"
    echo "  • WhatsApp / Telegram"
    echo "  • Email ou Pen USB"
    echo ""
    echo "Ele só precisa de descompactar e abrir o 'dashboard.html'"
    echo "ou o 'video_analyzer.html' diretamente no navegador dele!"
    echo "--------------------------------------------------"
else
    echo "❌ Erro ao criar o pacote zip."
fi
