from geopy.distance import geodesic
from app.models import LocalDescarte, TipoMaterial, MaterialAceito
from app import db
from sqlalchemy import and_
import random
import math

class LocationService:
    
    # Tipos de comércios locais que podem servir como pontos de coleta
    COMERCIOS_SIMULADOS = [
        {
            'tipo': 'Supermercado',
            'nomes': ['Extra', 'Carrefour', 'Pão de Açúcar', 'Walmart', 'Big', 'Atacadão'],
            'materiais': ['plastico', 'papel', 'vidro', 'metal'],
            'emoji': '🛒'
        },
        {
            'tipo': 'Farmácia',
            'nomes': ['Drogasil', 'Droga Raia', 'Pacheco', 'Onofre', 'Drogaria São Paulo'],
            'materiais': ['pilhas', 'eletronico'],
            'emoji': '💊'
        },
        {
            'tipo': 'Shopping Center',
            'nomes': ['Shopping Ibirapuera', 'Shopping Morumbi', 'Shopping Eldorado', 'Shopping Vila Olímpia'],
            'materiais': ['plastico', 'papel', 'vidro', 'metal', 'eletronico'],
            'emoji': '🏬'
        },
        {
            'tipo': 'Escola',
            'nomes': ['EMEF', 'EMEI', 'Colégio Objetivo', 'Colégio Bandeirantes', 'Escola Estadual'],
            'materiais': ['papel', 'plastico'],
            'emoji': '🏫'
        },
        {
            'tipo': 'Posto de Gasolina',
            'nomes': ['Shell', 'Petrobras', 'Ipiranga', 'Ale', 'Raízen'],
            'materiais': ['plastico', 'metal'],
            'emoji': '⛽'
        },
        {
            'tipo': 'Banco',
            'nomes': ['Banco do Brasil', 'Itaú', 'Bradesco', 'Santander', 'Caixa Econômica'],
            'materiais': ['papel', 'plastico'],
            'emoji': '🏦'
        },
        {
            'tipo': 'Loja de Eletrônicos',
            'nomes': ['Magazine Luiza', 'Casas Bahia', 'Fast Shop', 'Extra Eletro'],
            'materiais': ['eletronico', 'pilhas'],
            'emoji': '📱'
        },
        {
            'tipo': 'Parque',
            'nomes': ['Parque Ibirapuera', 'Parque Villa-Lobos', 'Parque da Juventude', 'Parque Trianon'],
            'materiais': ['organico', 'papel', 'plastico'],
            'emoji': '🌳'
        }
    ]
    
    @staticmethod
    def generate_nearby_points(user_lat, user_lon, radius_km=5, num_points=8):
        """
        Gera pontos simulados ao redor da localização do usuário
        """
        points = []
        
        for i in range(num_points):
            # Gerar coordenadas aleatórias dentro do raio
            angle = random.uniform(0, 2 * math.pi)
            distance = random.uniform(0.5, radius_km)
            
            # Converter distância para graus (aproximadamente)
            lat_offset = (distance / 111.0) * math.cos(angle)
            lon_offset = (distance / (111.0 * math.cos(math.radians(user_lat)))) * math.sin(angle)
            
            new_lat = user_lat + lat_offset
            new_lon = user_lon + lon_offset
            
            # Selecionar tipo de comércio aleatório
            comercio = random.choice(LocationService.COMERCIOS_SIMULADOS)
            nome_base = random.choice(comercio['nomes'])
            
            # Gerar endereço simulado
            ruas = ['Rua das Flores', 'Av. Paulista', 'Rua Augusta', 'Av. Faria Lima', 
                   'Rua Oscar Freire', 'Av. Rebouças', 'Rua Consolação', 'Av. Brasil']
            numero = random.randint(100, 9999)
            endereco = f"{random.choice(ruas)}, {numero}"
            
            point = {
                'id': f'sim_{i}',
                'nome': f"{nome_base} - {comercio['tipo']}",
                'endereco': endereco,
                'latitude': new_lat,
                'longitude': new_lon,
                'telefone': f"(11) {random.randint(1000,9999)}-{random.randint(1000,9999)}",
                'email': f"contato@{nome_base.lower().replace(' ', '')}.com",
                'materiais_aceitos': comercio['materiais'],
                'distance_km': round(distance, 2),
                'tipo_comercio': comercio['tipo'],
                'emoji': comercio['emoji'],
                'horarios': LocationService.generate_horarios(),
                'simulado': True
            }
            
            points.append(point)
        
        return sorted(points, key=lambda x: x['distance_km'])
    
    @staticmethod
    def generate_horarios():
        """
        Gera horários simulados para os pontos de coleta
        """
        horarios_tipos = [
            {
                'segunda': {'abertura': '08:00', 'fechamento': '18:00'},
                'terca': {'abertura': '08:00', 'fechamento': '18:00'},
                'quarta': {'abertura': '08:00', 'fechamento': '18:00'},
                'quinta': {'abertura': '08:00', 'fechamento': '18:00'},
                'sexta': {'abertura': '08:00', 'fechamento': '18:00'},
                'sabado': {'abertura': '08:00', 'fechamento': '14:00'},
                'domingo': 'fechado'
            },
            {
                'segunda': {'abertura': '07:00', 'fechamento': '22:00'},
                'terca': {'abertura': '07:00', 'fechamento': '22:00'},
                'quarta': {'abertura': '07:00', 'fechamento': '22:00'},
                'quinta': {'abertura': '07:00', 'fechamento': '22:00'},
                'sexta': {'abertura': '07:00', 'fechamento': '22:00'},
                'sabado': {'abertura': '07:00', 'fechamento': '22:00'},
                'domingo': {'abertura': '08:00', 'fechamento': '20:00'}
            },
            {
                'segunda': {'abertura': '10:00', 'fechamento': '22:00'},
                'terca': {'abertura': '10:00', 'fechamento': '22:00'},
                'quarta': {'abertura': '10:00', 'fechamento': '22:00'},
                'quinta': {'abertura': '10:00', 'fechamento': '22:00'},
                'sexta': {'abertura': '10:00', 'fechamento': '22:00'},
                'sabado': {'abertura': '10:00', 'fechamento': '22:00'},
                'domingo': {'abertura': '14:00', 'fechamento': '20:00'}
            }
        ]
        
        return random.choice(horarios_tipos)
    
    @staticmethod
    def find_nearby_locations(user_lat, user_lon, material_type, radius_km=10):
        """
        Encontra locais de descarte próximos que aceitem o tipo de material
        Combina dados reais do banco com pontos simulados
        """
        try:
            # Primeiro, buscar locais reais do banco de dados
            query = db.session.query(LocalDescarte).join(
                MaterialAceito, LocalDescarte.id == MaterialAceito.local_id
            ).join(
                TipoMaterial, MaterialAceito.material_id == TipoMaterial.id
            ).filter(
                TipoMaterial.nome.ilike(f'%{material_type}%')
            )
            
            locations = query.all()
            
            # Calcular distâncias e filtrar por raio
            nearby_locations = []
            user_location = (user_lat, user_lon)
            
            for location in locations:
                if location.latitude and location.longitude:
                    location_coords = (location.latitude, location.longitude)
                    distance = geodesic(user_location, location_coords).kilometers
                    
                    if distance <= radius_km:
                        location_data = location.to_dict()
                        location_data['distance_km'] = round(distance, 2)
                        location_data['emoji'] = '♻️'
                        location_data['simulado'] = False
                        nearby_locations.append(location_data)
            
            # Se não encontrou locais suficientes, adicionar pontos simulados
            if len(nearby_locations) < 3:
                simulated_points = LocationService.generate_nearby_points(
                    user_lat, user_lon, radius_km, 6
                )
                
                # Filtrar pontos simulados que aceitem o material
                for point in simulated_points:
                    if material_type in point['materiais_aceitos']:
                        nearby_locations.append(point)
            
            # Ordenar por distância
            nearby_locations.sort(key=lambda x: x['distance_km'])
            
            # Limitar a 10 resultados
            nearby_locations = nearby_locations[:10]
            
            return {
                'success': True,
                'locations': nearby_locations,
                'total_found': len(nearby_locations),
                'has_simulated': any(loc.get('simulado', False) for loc in nearby_locations)
            }
            
        except Exception as e:
            # Em caso de erro, retornar apenas pontos simulados
            simulated_points = LocationService.generate_nearby_points(
                user_lat, user_lon, radius_km, 8
            )
            
            # Filtrar por material
            filtered_points = [p for p in simulated_points if material_type in p['materiais_aceitos']]
            
            return {
                'success': True,
                'locations': filtered_points,
                'total_found': len(filtered_points),
                'has_simulated': True,
                'error_fallback': str(e)
            }
    
    @staticmethod
    def find_locations_by_category(user_lat, user_lon, category, radius_km=10):
        """
        Encontra locais por categoria de material
        """
        try:
            # Buscar locais reais
            query = db.session.query(LocalDescarte).join(
                MaterialAceito, LocalDescarte.id == MaterialAceito.local_id
            ).join(
                TipoMaterial, MaterialAceito.material_id == TipoMaterial.id
            ).filter(
                TipoMaterial.categoria == category
            )
            
            locations = query.all()
            
            nearby_locations = []
            user_location = (user_lat, user_lon)
            
            for location in locations:
                if location.latitude and location.longitude:
                    location_coords = (location.latitude, location.longitude)
                    distance = geodesic(user_location, location_coords).kilometers
                    
                    if distance <= radius_km:
                        location_data = location.to_dict()
                        location_data['distance_km'] = round(distance, 2)
                        location_data['emoji'] = '♻️'
                        location_data['simulado'] = False
                        nearby_locations.append(location_data)
            
            # Adicionar pontos simulados se necessário
            if len(nearby_locations) < 3:
                simulated_points = LocationService.generate_nearby_points(
                    user_lat, user_lon, radius_km, 6
                )
                nearby_locations.extend(simulated_points)
            
            nearby_locations.sort(key=lambda x: x['distance_km'])
            
            return {
                'success': True,
                'locations': nearby_locations[:10],
                'total_found': len(nearby_locations[:10]),
                'has_simulated': any(loc.get('simulado', False) for loc in nearby_locations[:10])
            }
            
        except Exception as e:
            # Fallback para pontos simulados
            simulated_points = LocationService.generate_nearby_points(
                user_lat, user_lon, radius_km, 8
            )
            
            return {
                'success': True,
                'locations': simulated_points,
                'total_found': len(simulated_points),
                'has_simulated': True,
                'error_fallback': str(e)
            }
    
    @staticmethod
    def get_location_details(location_id):
        """
        Obtém detalhes completos de um local específico
        """
        try:
            location = LocalDescarte.query.get(location_id)
            if not location:
                return {
                    'success': False,
                    'error': 'Local não encontrado',
                    'location': None
                }
            
            # Buscar materiais aceitos
            materiais_aceitos = db.session.query(TipoMaterial).join(
                MaterialAceito, TipoMaterial.id == MaterialAceito.material_id
            ).filter(
                MaterialAceito.local_id == location_id
            ).all()
            
            location_data = location.to_dict()
            location_data['materiais_detalhados'] = [material.to_dict() for material in materiais_aceitos]
            location_data['emoji'] = '♻️'
            
            return {
                'success': True,
                'location': location_data
            }
            
        except Exception as e:
            return {
                'success': False,
                'error': str(e),
                'location': None
            }
    
    @staticmethod
    def is_location_open(location_id, day_of_week=None, current_time=None):
        """
        Verifica se um local está aberto
        day_of_week: 0=segunda, 1=terça, ..., 6=domingo
        current_time: formato "HH:MM"
        """
        try:
            location = LocalDescarte.query.get(location_id)
            if not location or not location.horarios:
                return {
                    'success': False,
                    'is_open': False,
                    'message': 'Horários não disponíveis'
                }
            
            if day_of_week is None or current_time is None:
                return {
                    'success': True,
                    'horarios': location.horarios,
                    'message': 'Consulte os horários disponíveis'
                }
            
            days = ['segunda', 'terca', 'quarta', 'quinta', 'sexta', 'sabado', 'domingo']
            day_name = days[day_of_week]
            
            if day_name not in location.horarios:
                return {
                    'success': True,
                    'is_open': False,
                    'message': f'Fechado às {day_name}s'
                }
            
            day_schedule = location.horarios[day_name]
            if day_schedule == 'fechado':
                return {
                    'success': True,
                    'is_open': False,
                    'message': f'Fechado às {day_name}s'
                }
            
            # Verificar se está dentro do horário
            if 'abertura' in day_schedule and 'fechamento' in day_schedule:
                abertura = day_schedule['abertura']
                fechamento = day_schedule['fechamento']
                
                if abertura <= current_time <= fechamento:
                    return {
                        'success': True,
                        'is_open': True,
                        'message': f'Aberto até {fechamento}'
                    }
                else:
                    return {
                        'success': True,
                        'is_open': False,
                        'message': f'Fechado. Abre às {abertura}'
                    }
            
            return {
                'success': True,
                'is_open': None,
                'message': 'Horário não especificado',
                'horarios': day_schedule
            }
            
        except Exception as e:
            return {
                'success': False,
                'error': str(e),
                'is_open': False
            }
