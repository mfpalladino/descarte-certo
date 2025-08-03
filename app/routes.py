from flask import Blueprint, request, jsonify, render_template, current_app, send_from_directory
from werkzeug.utils import secure_filename
import os
from datetime import datetime

from app.services.bedrock_service import BedrockService
from app.services.location_service import LocationService
from app.services.image_service import ImageService
from app.models import HistoricoIdentificacao, TipoMaterial
from app import db

main = Blueprint('main', __name__)

@main.route('/')
def index():
    """
    Página inicial da aplicação
    """
    return render_template('index.html')

@main.route('/uploads/<filename>')
def uploaded_file(filename):
    """
    Serve arquivos de upload (thumbnails)
    """
    return send_from_directory(current_app.config['UPLOAD_FOLDER'], filename)

@main.route('/api/identify', methods=['POST'])
def identify_material():
    """
    Endpoint para identificação de material via imagem
    """
    try:
        # Verificar se foi enviado um arquivo
        if 'image' not in request.files:
            return jsonify({
                'success': False,
                'error': 'Nenhuma imagem foi enviada'
            }), 400
        
        file = request.files['image']
        
        # Obter localização do usuário (opcional)
        user_lat = request.form.get('latitude', type=float)
        user_lon = request.form.get('longitude', type=float)
        user_location = f"{user_lat},{user_lon}" if user_lat and user_lon else None
        
        # Salvar imagem
        image_result = ImageService.save_uploaded_image(file)
        if not image_result['success']:
            return jsonify(image_result), 400
        
        filepath = image_result['filepath']
        filename = os.path.basename(filepath)
        
        # Identificar material usando Bedrock
        bedrock_service = BedrockService()
        identification_result = bedrock_service.identify_material(filepath, user_location)
        
        if identification_result['success']:
            # Adicionar caminho da imagem para thumbnail
            identification_result['image_url'] = f'/uploads/{filename}'
            
            # Salvar no histórico
            try:
                # Buscar ou criar tipo de material
                material_type = None
                if identification_result['material']:
                    material_type = TipoMaterial.query.filter_by(
                        nome=identification_result['material']
                    ).first()
                
                # Criar registro no histórico
                historico = HistoricoIdentificacao(
                    imagem_path=filepath,
                    material_identificado_id=material_type.id if material_type else None,
                    confianca=identification_result['confidence'],
                    resposta_ia=identification_result,
                    latitude_usuario=user_lat,
                    longitude_usuario=user_lon
                )
                
                db.session.add(historico)
                db.session.commit()
                
                identification_result['historico_id'] = historico.id
                
            except Exception as e:
                current_app.logger.error(f"Erro ao salvar histórico: {str(e)}")
                # Continua mesmo se não conseguir salvar o histórico
        
        return jsonify(identification_result)
        
    except Exception as e:
        current_app.logger.error(f"Erro na identificação: {str(e)}")
        return jsonify({
            'success': False,
            'error': 'Erro interno do servidor'
        }), 500

@main.route('/api/locations/nearby', methods=['GET'])
def find_nearby_locations():
    """
    Encontra locais de descarte próximos
    """
    try:
        # Parâmetros obrigatórios
        user_lat = request.args.get('latitude', type=float)
        user_lon = request.args.get('longitude', type=float)
        material_type = request.args.get('material')
        
        if not all([user_lat, user_lon, material_type]):
            return jsonify({
                'success': False,
                'error': 'Parâmetros obrigatórios: latitude, longitude, material'
            }), 400
        
        # Parâmetros opcionais
        radius_km = request.args.get('radius', default=10, type=int)
        
        # Buscar locais
        result = LocationService.find_nearby_locations(
            user_lat, user_lon, material_type, radius_km
        )
        
        return jsonify(result)
        
    except Exception as e:
        current_app.logger.error(f"Erro ao buscar locais: {str(e)}")
        return jsonify({
            'success': False,
            'error': 'Erro interno do servidor'
        }), 500

@main.route('/api/locations/category', methods=['GET'])
def find_locations_by_category():
    """
    Encontra locais por categoria de material
    """
    try:
        user_lat = request.args.get('latitude', type=float)
        user_lon = request.args.get('longitude', type=float)
        category = request.args.get('category')
        
        if not all([user_lat, user_lon, category]):
            return jsonify({
                'success': False,
                'error': 'Parâmetros obrigatórios: latitude, longitude, category'
            }), 400
        
        radius_km = request.args.get('radius', default=10, type=int)
        
        result = LocationService.find_locations_by_category(
            user_lat, user_lon, category, radius_km
        )
        
        return jsonify(result)
        
    except Exception as e:
        current_app.logger.error(f"Erro ao buscar locais por categoria: {str(e)}")
        return jsonify({
            'success': False,
            'error': 'Erro interno do servidor'
        }), 500

@main.route('/api/locations/<int:location_id>', methods=['GET'])
def get_location_details(location_id):
    """
    Obtém detalhes de um local específico
    """
    try:
        result = LocationService.get_location_details(location_id)
        return jsonify(result)
        
    except Exception as e:
        current_app.logger.error(f"Erro ao obter detalhes do local: {str(e)}")
        return jsonify({
            'success': False,
            'error': 'Erro interno do servidor'
        }), 500

@main.route('/api/locations/<int:location_id>/status', methods=['GET'])
def check_location_status(location_id):
    """
    Verifica se um local está aberto
    """
    try:
        # Obter data/hora atual ou dos parâmetros
        now = datetime.now()
        day_of_week = request.args.get('day', default=now.weekday(), type=int)
        current_time = request.args.get('time', default=now.strftime('%H:%M'))
        
        result = LocationService.is_location_open(location_id, day_of_week, current_time)
        return jsonify(result)
        
    except Exception as e:
        current_app.logger.error(f"Erro ao verificar status do local: {str(e)}")
        return jsonify({
            'success': False,
            'error': 'Erro interno do servidor'
        }), 500

@main.route('/api/materials', methods=['GET'])
def list_materials():
    """
    Lista todos os tipos de materiais cadastrados
    """
    try:
        materials = TipoMaterial.query.all()
        return jsonify({
            'success': True,
            'materials': [material.to_dict() for material in materials]
        })
        
    except Exception as e:
        current_app.logger.error(f"Erro ao listar materiais: {str(e)}")
        return jsonify({
            'success': False,
            'error': 'Erro interno do servidor'
        }), 500

@main.route('/api/history', methods=['GET'])
def get_identification_history():
    """
    Obtém histórico de identificações
    """
    try:
        limit = request.args.get('limit', default=50, type=int)
        
        historico = HistoricoIdentificacao.query.order_by(
            HistoricoIdentificacao.created_at.desc()
        ).limit(limit).all()
        
        history_data = []
        for item in historico:
            data = {
                'id': item.id,
                'created_at': item.created_at.isoformat(),
                'confianca': item.confianca,
                'latitude_usuario': item.latitude_usuario,
                'longitude_usuario': item.longitude_usuario
            }
            
            if item.material_identificado:
                data['material'] = item.material_identificado.to_dict()
            
            if item.resposta_ia:
                data['resposta_ia'] = item.resposta_ia
            
            history_data.append(data)
        
        return jsonify({
            'success': True,
            'history': history_data,
            'total': len(history_data)
        })
        
    except Exception as e:
        current_app.logger.error(f"Erro ao obter histórico: {str(e)}")
        return jsonify({
            'success': False,
            'error': 'Erro interno do servidor'
        }), 500

@main.route('/api/health', methods=['GET'])
def health_check():
    """
    Endpoint de health check
    """
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.utcnow().isoformat(),
        'version': '1.0.0'
    })

# Tratamento de erros
@main.errorhandler(404)
def not_found(error):
    return jsonify({
        'success': False,
        'error': 'Endpoint não encontrado'
    }), 404

@main.errorhandler(500)
def internal_error(error):
    return jsonify({
        'success': False,
        'error': 'Erro interno do servidor'
    }), 500
