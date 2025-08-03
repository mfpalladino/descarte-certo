#!/usr/bin/env python3

import os
import sys
import subprocess

def check_python_version():
    """Verifica se a versão do Python é adequada"""
    if sys.version_info < (3, 8):
        print("❌ Python 3.8+ é necessário")
        return False
    print(f"✅ Python {sys.version.split()[0]} detectado")
    return True

def create_virtual_environment():
    """Cria ambiente virtual se não existir"""
    if not os.path.exists('venv'):
        print("📦 Criando ambiente virtual...")
        subprocess.run([sys.executable, '-m', 'venv', 'venv'])
        print("✅ Ambiente virtual criado")
    else:
        print("✅ Ambiente virtual já existe")

def install_dependencies():
    """Instala dependências"""
    print("📥 Instalando dependências...")
    
    # Determinar o comando pip baseado no OS
    if os.name == 'nt':  # Windows
        pip_cmd = 'venv\\Scripts\\pip'
    else:  # Unix/Linux/Mac
        pip_cmd = 'venv/bin/pip'
    
    try:
        subprocess.run([pip_cmd, 'install', '-r', 'requirements.txt'], check=True)
        print("✅ Dependências instaladas")
        return True
    except subprocess.CalledProcessError:
        print("❌ Erro ao instalar dependências")
        return False

def create_env_file():
    """Cria arquivo .env se não existir"""
    if not os.path.exists('.env'):
        if os.path.exists('.env.example'):
            print("📝 Criando arquivo .env...")
            with open('.env.example', 'r') as example:
                content = example.read()
            
            with open('.env', 'w') as env_file:
                env_file.write(content)
            
            print("✅ Arquivo .env criado")
            print("⚠️  IMPORTANTE: Configure suas credenciais AWS no arquivo .env")
        else:
            print("❌ Arquivo .env.example não encontrado")
    else:
        print("✅ Arquivo .env já existe")

def check_aws_credentials():
    """Verifica se as credenciais AWS estão configuradas"""
    try:
        import boto3
        session = boto3.Session()
        credentials = session.get_credentials()
        
        if credentials:
            print("✅ Credenciais AWS encontradas")
            return True
        else:
            print("⚠️  Credenciais AWS não encontradas")
            print("   Configure via AWS CLI ou arquivo .env")
            return False
    except ImportError:
        print("⚠️  boto3 não instalado ainda")
        return False

def main():
    print("🚀 Setup do Descarte Certo")
    print("=" * 40)
    
    # Verificar Python
    if not check_python_version():
        return
    
    # Criar ambiente virtual
    create_virtual_environment()
    
    # Instalar dependências
    if not install_dependencies():
        return
    
    # Criar arquivo .env
    create_env_file()
    
    # Verificar credenciais AWS
    check_aws_credentials()
    
    print("\n" + "=" * 40)
    print("🎉 Setup concluído!")
    print("\nPróximos passos:")
    print("1. Configure suas credenciais AWS no arquivo .env")
    print("2. Ative o ambiente virtual:")
    
    if os.name == 'nt':  # Windows
        print("   venv\\Scripts\\activate")
    else:  # Unix/Linux/Mac
        print("   source venv/bin/activate")
    
    print("3. Execute a aplicação:")
    print("   python run.py")
    print("4. Acesse: http://localhost:5000")

if __name__ == '__main__':
    main()
