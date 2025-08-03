#!/usr/bin/env python3

import requests
import json
import os

def test_health_check():
    """Testa o endpoint de health check"""
    try:
        response = requests.get('http://localhost:5000/api/health')
        print(f"Health Check: {response.status_code}")
        print(json.dumps(response.json(), indent=2))
        return response.status_code == 200
    except Exception as e:
        print(f"Erro no health check: {e}")
        return False

def test_list_materials():
    """Testa a listagem de materiais"""
    try:
        response = requests.get('http://localhost:5000/api/materials')
        print(f"List Materials: {response.status_code}")
        data = response.json()
        print(f"Total de materiais: {len(data.get('materials', []))}")
        return response.status_code == 200
    except Exception as e:
        print(f"Erro ao listar materiais: {e}")
        return False

def test_find_locations():
    """Testa a busca de locais próximos"""
    try:
        # Coordenadas de São Paulo
        params = {
            'latitude': -23.5505,
            'longitude': -46.6333,
            'material': 'plastico',
            'radius': 20
        }
        
        response = requests.get('http://localhost:5000/api/locations/nearby', params=params)
        print(f"Find Locations: {response.status_code}")
        data = response.json()
        print(f"Locais encontrados: {data.get('total_found', 0)}")
        return response.status_code == 200
    except Exception as e:
        print(f"Erro ao buscar locais: {e}")
        return False

def test_image_upload():
    """Testa o upload de imagem (simulado)"""
    try:
        # Criar uma imagem de teste simples
        from PIL import Image
        import io
        
        # Criar imagem de teste
        img = Image.new('RGB', (100, 100), color='red')
        img_bytes = io.BytesIO()
        img.save(img_bytes, format='JPEG')
        img_bytes.seek(0)
        
        files = {'image': ('test.jpg', img_bytes, 'image/jpeg')}
        data = {
            'latitude': -23.5505,
            'longitude': -46.6333
        }
        
        response = requests.post('http://localhost:5000/api/identify', files=files, data=data)
        print(f"Image Upload: {response.status_code}")
        
        if response.status_code == 200:
            result = response.json()
            print(f"Material identificado: {result.get('material', 'N/A')}")
            print(f"Confiança: {result.get('confidence', 0)}")
        else:
            print(f"Erro: {response.text}")
            
        return response.status_code == 200
    except Exception as e:
        print(f"Erro no upload de imagem: {e}")
        return False

def main():
    print("🧪 Testando Descarte Certo API")
    print("=" * 40)
    
    tests = [
        ("Health Check", test_health_check),
        ("List Materials", test_list_materials),
        ("Find Locations", test_find_locations),
        ("Image Upload", test_image_upload)
    ]
    
    results = []
    for test_name, test_func in tests:
        print(f"\n🔍 Executando: {test_name}")
        try:
            success = test_func()
            results.append((test_name, success))
            print(f"✅ {test_name}: {'PASSOU' if success else 'FALHOU'}")
        except Exception as e:
            print(f"❌ {test_name}: ERRO - {e}")
            results.append((test_name, False))
    
    print("\n" + "=" * 40)
    print("📊 Resumo dos Testes:")
    passed = sum(1 for _, success in results if success)
    total = len(results)
    
    for test_name, success in results:
        status = "✅ PASSOU" if success else "❌ FALHOU"
        print(f"  {test_name}: {status}")
    
    print(f"\nResultado: {passed}/{total} testes passaram")
    
    if passed == total:
        print("🎉 Todos os testes passaram!")
    else:
        print("⚠️  Alguns testes falharam. Verifique a configuração.")

if __name__ == '__main__':
    main()
