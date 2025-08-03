import os
import uuid
import time
from PIL import Image, ExifTags
from werkzeug.utils import secure_filename
from flask import current_app

class ImageService:
    
    @staticmethod
    def allowed_file(filename):
        """
        Verifica se o arquivo tem uma extensão permitida
        """
        return '.' in filename and \
               filename.rsplit('.', 1)[1].lower() in current_app.config['ALLOWED_EXTENSIONS']
    
    @staticmethod
    def save_uploaded_image(file):
        """
        Salva uma imagem enviada pelo usuário
        """
        try:
            if not file or file.filename == '':
                return {
                    'success': False,
                    'error': 'Nenhum arquivo selecionado',
                    'filepath': None
                }
            
            if not ImageService.allowed_file(file.filename):
                return {
                    'success': False,
                    'error': 'Tipo de arquivo não permitido',
                    'filepath': None
                }
            
            # Gerar nome único para o arquivo
            filename = secure_filename(file.filename)
            unique_filename = f"{uuid.uuid4().hex}_{filename}"
            filepath = os.path.join(current_app.config['UPLOAD_FOLDER'], unique_filename)
            
            # Salvar arquivo temporariamente
            file.save(filepath)
            
            # Processar e otimizar a imagem
            processed_path = ImageService.process_image(filepath)
            
            # Remover arquivo original se foi processado
            if processed_path != filepath:
                os.remove(filepath)
                filepath = processed_path
            
            return {
                'success': True,
                'filepath': filepath,
                'filename': unique_filename
            }
            
        except Exception as e:
            return {
                'success': False,
                'error': str(e),
                'filepath': None
            }
    
    @staticmethod
    def process_image(filepath):
        """
        Processa a imagem: redimensiona, corrige orientação, otimiza
        """
        try:
            with Image.open(filepath) as img:
                # Corrigir orientação baseada nos dados EXIF
                img = ImageService.correct_image_orientation(img)
                
                # Redimensionar se muito grande (max 1920x1920)
                max_size = 1920
                if img.width > max_size or img.height > max_size:
                    img.thumbnail((max_size, max_size), Image.Resampling.LANCZOS)
                
                # Converter para RGB se necessário
                if img.mode in ('RGBA', 'P'):
                    img = img.convert('RGB')
                
                # Salvar imagem processada
                processed_filename = f"processed_{os.path.basename(filepath)}"
                processed_path = os.path.join(
                    os.path.dirname(filepath), 
                    processed_filename
                )
                
                # Salvar com qualidade otimizada
                img.save(processed_path, 'JPEG', quality=85, optimize=True)
                
                return processed_path
                
        except Exception as e:
            current_app.logger.error(f"Erro ao processar imagem: {str(e)}")
            return filepath  # Retorna o arquivo original em caso de erro
    
    @staticmethod
    def correct_image_orientation(img):
        """
        Corrige a orientação da imagem baseada nos dados EXIF
        """
        try:
            # Obter dados EXIF
            exif = img._getexif()
            
            if exif is not None:
                # Procurar pela tag de orientação
                for tag, value in exif.items():
                    if tag in ExifTags.TAGS and ExifTags.TAGS[tag] == 'Orientation':
                        # Aplicar rotação baseada na orientação
                        if value == 3:
                            img = img.rotate(180, expand=True)
                        elif value == 6:
                            img = img.rotate(270, expand=True)
                        elif value == 8:
                            img = img.rotate(90, expand=True)
                        break
            
            return img
            
        except (AttributeError, KeyError, TypeError):
            # Se não conseguir ler EXIF, retorna imagem original
            return img
    
    @staticmethod
    def get_image_info(filepath):
        """
        Obtém informações sobre a imagem
        """
        try:
            with Image.open(filepath) as img:
                return {
                    'success': True,
                    'width': img.width,
                    'height': img.height,
                    'format': img.format,
                    'mode': img.mode,
                    'size_bytes': os.path.getsize(filepath)
                }
        except Exception as e:
            return {
                'success': False,
                'error': str(e)
            }
    
    @staticmethod
    def cleanup_old_images(max_age_hours=24):
        """
        Remove imagens antigas da pasta de upload
        """
        try:
            upload_folder = current_app.config['UPLOAD_FOLDER']
            current_time = time.time()
            max_age_seconds = max_age_hours * 3600
            
            removed_count = 0
            for filename in os.listdir(upload_folder):
                filepath = os.path.join(upload_folder, filename)
                
                if os.path.isfile(filepath):
                    file_age = current_time - os.path.getmtime(filepath)
                    
                    if file_age > max_age_seconds:
                        os.remove(filepath)
                        removed_count += 1
            
            return {
                'success': True,
                'removed_count': removed_count
            }
            
        except Exception as e:
            return {
                'success': False,
                'error': str(e),
                'removed_count': 0
            }
