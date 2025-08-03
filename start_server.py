#!/usr/bin/env python3

from app import create_app
import os

app = create_app()

# Garantir que o diretório uploads existe
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

if __name__ == '__main__':
    print("🌱 Descarte Certo - Servidor iniciando...")
    print("📍 Acesse: http://localhost:5000")
    print("🗺️ Funcionalidades implementadas:")
    print("   ✅ Mapa interativo com localização do usuário")
    print("   ✅ Pontos de coleta mostrados no mapa com emojis")
    print("   ✅ Thumbnail clicável da imagem analisada")
    print("   ✅ Rota mais curta ao clicar no thumbnail")
    print("   ✅ Integração com Google Maps")
    print("   🆕 Simulação de pontos baseados em comércios locais")
    print("   🆕 Marcadores com emojis de reciclagem personalizados")
    print("   🆕 Diferentes tipos de estabelecimentos:")
    print("       🛒 Supermercados  💊 Farmácias  🏬 Shopping Centers")
    print("       🏫 Escolas       ⛽ Postos     🏦 Bancos")
    print("       📱 Eletrônicos   🌳 Parques    ♻️ Ecopontos")
    print("\n🚀 Servidor rodando...")
    
    app.run(debug=True, host='0.0.0.0', port=5000)
