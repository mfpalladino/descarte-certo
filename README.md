# Descarte Certo

<div align="center">
  <img src="./images/team-descarte-certo.jpeg" alt="Time Descarte Certo - AWS Vibe Coding Dojo HackTown 2025" width="800" />
  <p><em>📸 Time Descarte Certo que desenvolveu este projeto com muito amor durante o AWS Vibe Coding Dojo no HackTown 2025! 💚</em></p>
</div>

---

## 💚 Desenvolvido com Amor

Este projeto foi criado durante o **AWS Vibe Coding Dojo** no **HackTown 2025** por uma equipe apaixonada por tecnologia e sustentabilidade! 🌱

> **"Transformando código em impacto ambiental, uma linha por vez."** ✨

---

Aplicação para identificação de materiais e localização de pontos de descarte adequados.

## Funcionalidades

- 📸 **Captura de foto do objeto** (câmera em tempo real ou upload)
- 🔍 **Identificação automática** do tipo de material via Amazon Bedrock
- 📍 **Localização de pontos de descarte próximos**
- ⏰ **Informações de horário de funcionamento**
- 🗺️ **Integração com mapas interativos**
- 📱 **Interface responsiva** para todos os dispositivos

## Stack Tecnológica

- **Backend**: Python + Flask
- **IA**: Amazon Bedrock (Claude/Titan para análise de imagens)
- **Banco**: SQLite (local) / PostgreSQL (produção)
- **Frontend**: HTML/CSS/JS com Leaflet Maps
- **Infraestrutura**: AWS (Lambda, API Gateway, S3)
- **Câmera**: WebRTC getUserMedia API

## Estrutura do Projeto

```
descarte-certo/
├── app/
│   ├── __init__.py
│   ├── routes.py          # Rotas da API
│   ├── models.py          # Modelos de dados
│   ├── services/
│   │   ├── bedrock_service.py    # Integração com Bedrock
│   │   ├── location_service.py   # Lógica de localização
│   │   └── image_service.py      # Processamento de imagens
│   └── templates/         # Templates HTML
├── data/
│   ├── locais_descarte.json     # Dados iniciais dos locais
│   └── materiais.json           # Tipos de materiais
├── tests/
├── requirements.txt
├── config.py
├── run.py
└── start_server.py       # Servidor principal
```

## Desenvolvimento Local

### 1. Pré-requisitos

- Python 3.8+
- Conta AWS com acesso ao Bedrock
- AWS CLI configurado

### 2. Instalação

```bash
# Clonar o repositório
git clone <repo-url>
cd descarte-certo

# Criar ambiente virtual
python -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate     # Windows

# Instalar dependências
pip install -r requirements.txt
```

### 3. Configuração

```bash
# Copiar arquivo de configuração
cp .env.example .env

# Editar .env com suas credenciais AWS
nano .env
```

Configurar as seguintes variáveis no arquivo `.env`:

```env
SECRET_KEY=sua-chave-secreta-aqui
AWS_REGION=us-east-1
AWS_ACCESS_KEY_ID=sua-access-key
AWS_SECRET_ACCESS_KEY=sua-secret-key
BEDROCK_MODEL_ID=anthropic.claude-3-sonnet-20240229-v1:0
```

### 4. Executar a aplicação

```bash
# Inicializar banco de dados (primeira vez)
python run.py

# Iniciar servidor de desenvolvimento
python start_server.py

# A aplicação estará disponível em:
# http://localhost:5000
```

### 5. Testar a API

```bash
# Executar testes básicos
python test_app.py
```

## 📷 Nova Funcionalidade: Câmera em Tempo Real

Agora você pode capturar fotos diretamente do seu dispositivo!

### Como usar:
1. **Clique em "📷 Usar Câmera"**
2. **Permita o acesso** quando solicitado
3. **Posicione o objeto** na frente da câmera
4. **Clique em "📸 Capturar Foto"**
5. **Analise automaticamente** a imagem

### Compatibilidade:
- ✅ Desktop/Laptop com webcam
- ✅ Smartphones (Android/iOS)
- ✅ Tablets (Android/iPad)
- ✅ Todos os navegadores modernos

## 🌟 Sobre o HackTown 2025

Este projeto nasceu durante o **AWS Vibe Coding Dojo** no **HackTown 2025**, onde desenvolvedores apaixonados se reuniram para criar soluções que fazem a diferença no mundo.

### 🎯 Nossa Missão
Facilitar o descarte consciente de materiais, conectando pessoas a pontos de coleta adequados através da tecnologia.

### 💡 Inspiração
Acreditamos que pequenas ações podem gerar grandes impactos ambientais. Cada material descartado corretamente é um passo em direção a um planeta mais sustentável.

---

## 🚀 Próximos Passos

- [ ] Implementar autenticação de usuários
- [ ] Adicionar mais tipos de materiais
- [ ] Integração com APIs de reciclagem
- [ ] App mobile nativo
- [ ] Gamificação (pontos por descarte correto)
- [ ] Parcerias com cooperativas de reciclagem

## 🤝 Contribuindo

Adoraríamos sua contribuição! Este projeto foi feito com amor e está aberto para melhorias.

1. Fork o projeto
2. Crie uma branch para sua feature (`git checkout -b feature/AmazingFeature`)
3. Commit suas mudanças (`git commit -m 'Add some AmazingFeature'`)
4. Push para a branch (`git push origin feature/AmazingFeature`)
5. Abra um Pull Request

## 📄 Licença

Este projeto está sob a licença MIT. Veja o arquivo `LICENSE` para mais detalhes.

## 💚 Agradecimentos

- **HackTown 2025** pela oportunidade incrível
- **AWS** pelas ferramentas e infraestrutura
- **Comunidade de desenvolvedores** pelo apoio
- **Todos que acreditam** em um futuro mais sustentável

---

<div align="center">
  <p><strong>🌱 Feito com 💚 durante o AWS Vibe Coding Dojo no HackTown 2025</strong></p>
  <p><em>"Código que transforma, tecnologia que preserva!"</em></p>
</div>
