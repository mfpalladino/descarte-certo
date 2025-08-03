# 📷 Como Usar a Câmera no Descarte Certo

## ✅ Funcionalidade Implementada

Agora você pode usar a câmera do seu dispositivo diretamente na aplicação Descarte Certo!

## 🚀 Como Usar

### 1. Iniciar o Servidor
```bash
cd /Users/mfpalla/aws/descarte-certo
source venv/bin/activate
python start_server.py
```

### 2. Acessar a Aplicação
- Abra seu navegador
- Acesse: `http://localhost:5000`

### 3. Usar a Câmera
1. **Clique no botão "📷 Usar Câmera"**
2. **Permita o acesso à câmera** quando solicitado pelo navegador
3. **Posicione o objeto** que deseja identificar na frente da câmera
4. **Clique em "📸 Capturar Foto"** quando estiver satisfeito com o enquadramento
5. **A foto será automaticamente processada** e você pode clicar em "🔍 Analisar Imagem"

## 🔧 Funcionalidades da Câmera

### ✅ Recursos Implementados:
- **📱 Acesso à câmera do dispositivo** (frontal e traseira)
- **📸 Captura de foto em tempo real**
- **🔄 Processamento automático** da imagem capturada
- **❌ Fechar câmera** a qualquer momento
- **🛡️ Tratamento de erros** para diferentes cenários

### 🎯 Preferências da Câmera:
- **Câmera traseira prioritária** (melhor para fotografar objetos)
- **Qualidade JPEG otimizada** (80% de qualidade)
- **Limpeza automática** dos recursos quando não utilizados

## 🔒 Permissões Necessárias

### Primeira Vez:
- O navegador solicitará permissão para acessar a câmera
- **Clique em "Permitir"** para habilitar a funcionalidade

### Se a Permissão for Negada:
1. **Chrome/Edge**: Clique no ícone da câmera na barra de endereços
2. **Firefox**: Clique no ícone do escudo/cadeado
3. **Safari**: Vá em Configurações > Sites > Câmera
4. **Selecione "Permitir"** para o site localhost:5000

## 📱 Compatibilidade

### ✅ Navegadores Suportados:
- **Chrome** (versão 53+)
- **Firefox** (versão 36+)
- **Safari** (versão 11+)
- **Edge** (versão 12+)

### ✅ Dispositivos Suportados:
- **Desktop** com webcam
- **Laptops** com câmera integrada
- **Smartphones** (Android/iOS)
- **Tablets** (Android/iPad)

## 🆚 Opções de Captura

Agora você tem **3 formas** de enviar imagens:

1. **📷 Usar Câmera** - Captura em tempo real
2. **📁 Selecionar Arquivo** - Upload de arquivo existente
3. **🖱️ Arrastar e Soltar** - Drag & drop na área de upload

## 🐛 Solução de Problemas

### Câmera não funciona:
- ✅ Verifique se o navegador tem permissão
- ✅ Teste em outro navegador
- ✅ Verifique se a câmera não está sendo usada por outro app
- ✅ Reinicie o navegador

### Erro de permissão:
- ✅ Limpe o cache do navegador
- ✅ Acesse via HTTPS se possível
- ✅ Verifique configurações de privacidade do sistema

### Qualidade da imagem:
- ✅ Certifique-se de ter boa iluminação
- ✅ Mantenha o objeto próximo à câmera
- ✅ Evite tremores ao capturar

## 🎯 Próximos Passos

Após capturar a foto:
1. **Insira suas coordenadas** ou clique em "Obter Localização Atual"
2. **Clique em "🔍 Analisar Imagem"**
3. **Veja os resultados** da identificação do material
4. **Encontre pontos de coleta próximos** no mapa
5. **Use as rotas** para chegar ao local de descarte

---

🌱 **Descarte Certo** - Agora com captura de câmera em tempo real!
