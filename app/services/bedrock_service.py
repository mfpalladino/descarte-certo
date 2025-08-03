import boto3
import json
import base64
from PIL import Image
import io
from flask import current_app

class BedrockService:
    def __init__(self):
        self.client = boto3.client(
            'bedrock-runtime',
            region_name=current_app.config['AWS_REGION']
        )
        self.model_id = current_app.config['BEDROCK_MODEL_ID']
    
    def identify_material(self, image_path, user_location=None):
        """
        Identifica o tipo de material na imagem usando Amazon Bedrock
        """
        try:
            # Carregar e processar a imagem
            image_data = self._prepare_image(image_path)
            
            # Criar prompt para identificação
            prompt = self._create_identification_prompt(user_location)
            
            # Preparar payload para o modelo
            payload = self._create_payload(prompt, image_data)
            
            # Fazer chamada para Bedrock
            response = self.client.invoke_model(
                modelId=self.model_id,
                body=json.dumps(payload)
            )
            
            # Processar resposta
            result = self._process_response(response)
            
            return result
            
        except Exception as e:
            current_app.logger.error(f"Erro ao identificar material: {str(e)}")
            return {
                'success': False,
                'error': str(e),
                'material': None,
                'confidence': 0,
                'description': None
            }
    
    def _prepare_image(self, image_path):
        """
        Prepara a imagem para envio ao Bedrock
        """
        with Image.open(image_path) as img:
            # Redimensionar se necessário (max 1024x1024 para otimizar)
            if img.width > 1024 or img.height > 1024:
                img.thumbnail((1024, 1024), Image.Resampling.LANCZOS)
            
            # Converter para RGB se necessário
            if img.mode != 'RGB':
                img = img.convert('RGB')
            
            # Converter para base64
            buffer = io.BytesIO()
            img.save(buffer, format='JPEG', quality=85)
            image_bytes = buffer.getvalue()
            
            return base64.b64encode(image_bytes).decode('utf-8')
    
    def _create_identification_prompt(self, user_location=None):
        """
        Cria o prompt para identificação do material
        """
        base_prompt = """
        Analise esta imagem e identifique o tipo de material/objeto para descarte.

        Responda APENAS em formato JSON com a seguinte estrutura:
        {
            "material": "nome_do_material",
            "categoria": "categoria_do_material",
            "confidence": 0.95,
            "description": "descrição detalhada do objeto",
            "disposal_tips": "dicas específicas de descarte"
        }

        Categorias possíveis:
        - plastico (garrafas PET, embalagens, sacolas)
        - papel (jornais, revistas, papelão)
        - vidro (garrafas, potes, vidros)
        - metal (latas, alumínio, ferro)
        - organico (restos de comida, cascas)
        - eletronico (celulares, computadores, pilhas)
        - perigoso (baterias, produtos químicos, lâmpadas)
        - textil (roupas, tecidos)
        - outros

        Seja específico na identificação e forneça dicas úteis de descarte.
        """
        
        if user_location:
            base_prompt += f"\nLocalização do usuário: {user_location}"
        
        return base_prompt
    
    def _create_payload(self, prompt, image_data):
        """
        Cria o payload para envio ao modelo Bedrock
        """
        if 'claude' in self.model_id.lower():
            return {
                "anthropic_version": "bedrock-2023-05-31",
                "max_tokens": 1000,
                "messages": [
                    {
                        "role": "user",
                        "content": [
                            {
                                "type": "image",
                                "source": {
                                    "type": "base64",
                                    "media_type": "image/jpeg",
                                    "data": image_data
                                }
                            },
                            {
                                "type": "text",
                                "text": prompt
                            }
                        ]
                    }
                ]
            }
        else:
            # Para outros modelos (Titan, etc.)
            return {
                "inputText": prompt,
                "textGenerationConfig": {
                    "maxTokenCount": 1000,
                    "temperature": 0.1,
                    "topP": 0.9
                }
            }
    
    def _process_response(self, response):
        """
        Processa a resposta do Bedrock
        """
        try:
            response_body = json.loads(response['body'].read())
            
            if 'claude' in self.model_id.lower():
                content = response_body['content'][0]['text']
            else:
                content = response_body['results'][0]['outputText']
            
            # Tentar extrair JSON da resposta
            try:
                # Procurar por JSON na resposta
                start_idx = content.find('{')
                end_idx = content.rfind('}') + 1
                
                if start_idx != -1 and end_idx != -1:
                    json_str = content[start_idx:end_idx]
                    result_data = json.loads(json_str)
                    
                    return {
                        'success': True,
                        'material': result_data.get('material'),
                        'categoria': result_data.get('categoria'),
                        'confidence': result_data.get('confidence', 0),
                        'description': result_data.get('description'),
                        'disposal_tips': result_data.get('disposal_tips'),
                        'raw_response': content
                    }
                else:
                    raise ValueError("JSON não encontrado na resposta")
                    
            except (json.JSONDecodeError, ValueError) as e:
                # Se não conseguir parsear JSON, retornar resposta raw
                return {
                    'success': True,
                    'material': 'outros',
                    'categoria': 'outros',
                    'confidence': 0.5,
                    'description': content,
                    'disposal_tips': 'Consulte um especialista em descarte',
                    'raw_response': content,
                    'parse_error': str(e)
                }
                
        except Exception as e:
            current_app.logger.error(f"Erro ao processar resposta do Bedrock: {str(e)}")
            return {
                'success': False,
                'error': str(e),
                'material': None,
                'confidence': 0,
                'description': None
            }
