from app import db
from datetime import datetime
from sqlalchemy import JSON

class LocalDescarte(db.Model):
    __tablename__ = 'locais_descarte'
    
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(200), nullable=False)
    endereco = db.Column(db.String(500), nullable=False)
    latitude = db.Column(db.Float)
    longitude = db.Column(db.Float)
    telefone = db.Column(db.String(20))
    email = db.Column(db.String(100))
    
    # Horários de funcionamento (JSON)
    horarios = db.Column(JSON)
    
    # Tipos de materiais aceitos
    materiais_aceitos = db.relationship('MaterialAceito', backref='local', lazy=True)
    
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f'<LocalDescarte {self.nome}>'
    
    def to_dict(self):
        return {
            'id': self.id,
            'nome': self.nome,
            'endereco': self.endereco,
            'latitude': self.latitude,
            'longitude': self.longitude,
            'telefone': self.telefone,
            'email': self.email,
            'horarios': self.horarios,
            'materiais_aceitos': [ma.material.nome for ma in self.materiais_aceitos]
        }

class TipoMaterial(db.Model):
    __tablename__ = 'tipos_material'
    
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False, unique=True)
    descricao = db.Column(db.Text)
    categoria = db.Column(db.String(50))  # Ex: reciclável, orgânico, perigoso
    cor_identificacao = db.Column(db.String(7))  # Código hex da cor
    
    # Palavras-chave para identificação via IA
    palavras_chave = db.Column(JSON)
    
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f'<TipoMaterial {self.nome}>'
    
    def to_dict(self):
        return {
            'id': self.id,
            'nome': self.nome,
            'descricao': self.descricao,
            'categoria': self.categoria,
            'cor_identificacao': self.cor_identificacao,
            'palavras_chave': self.palavras_chave
        }

class MaterialAceito(db.Model):
    __tablename__ = 'materiais_aceitos'
    
    id = db.Column(db.Integer, primary_key=True)
    local_id = db.Column(db.Integer, db.ForeignKey('locais_descarte.id'), nullable=False)
    material_id = db.Column(db.Integer, db.ForeignKey('tipos_material.id'), nullable=False)
    
    # Informações específicas sobre como este local aceita este material
    observacoes = db.Column(db.Text)
    preco = db.Column(db.Float)  # Se houver custo
    
    material = db.relationship('TipoMaterial', backref='locais_aceitos')
    
    def __repr__(self):
        return f'<MaterialAceito {self.local_id}-{self.material_id}>'

class HistoricoIdentificacao(db.Model):
    __tablename__ = 'historico_identificacoes'
    
    id = db.Column(db.Integer, primary_key=True)
    imagem_path = db.Column(db.String(500))
    material_identificado_id = db.Column(db.Integer, db.ForeignKey('tipos_material.id'))
    confianca = db.Column(db.Float)  # Nível de confiança da IA
    
    # Resposta completa da IA
    resposta_ia = db.Column(JSON)
    
    # Localização do usuário no momento da identificação
    latitude_usuario = db.Column(db.Float)
    longitude_usuario = db.Column(db.Float)
    
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    material_identificado = db.relationship('TipoMaterial', backref='identificacoes')
    
    def __repr__(self):
        return f'<HistoricoIdentificacao {self.id}>'
