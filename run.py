#!/usr/bin/env python3

import os
from app import create_app, db
from app.models import LocalDescarte, TipoMaterial, MaterialAceito

# Criar aplicação
app = create_app()

# Função removida - before_first_request foi depreciado no Flask 3.x
# As tabelas serão criadas automaticamente quando necessário

@app.cli.command()
def init_db():
    """
    Inicializa o banco de dados com dados de exemplo
    """
    print("Criando tabelas...")
    db.create_all()
    
    print("Inserindo dados de exemplo...")
    
    # Criar tipos de materiais
    materiais = [
        {
            'nome': 'plastico',
            'descricao': 'Garrafas PET, embalagens plásticas, sacolas',
            'categoria': 'reciclavel',
            'cor_identificacao': '#FFD700',
            'palavras_chave': ['garrafa', 'pet', 'plastico', 'embalagem', 'sacola']
        },
        {
            'nome': 'papel',
            'descricao': 'Jornais, revistas, papelão, papel de escritório',
            'categoria': 'reciclavel',
            'cor_identificacao': '#4169E1',
            'palavras_chave': ['papel', 'jornal', 'revista', 'papelao', 'cartao']
        },
        {
            'nome': 'vidro',
            'descricao': 'Garrafas de vidro, potes, frascos',
            'categoria': 'reciclavel',
            'cor_identificacao': '#32CD32',
            'palavras_chave': ['vidro', 'garrafa', 'pote', 'frasco']
        },
        {
            'nome': 'metal',
            'descricao': 'Latas de alumínio, ferro, aço',
            'categoria': 'reciclavel',
            'cor_identificacao': '#C0C0C0',
            'palavras_chave': ['lata', 'aluminio', 'ferro', 'aco', 'metal']
        },
        {
            'nome': 'organico',
            'descricao': 'Restos de comida, cascas de frutas, folhas',
            'categoria': 'organico',
            'cor_identificacao': '#8B4513',
            'palavras_chave': ['comida', 'fruta', 'casca', 'folha', 'organico']
        },
        {
            'nome': 'eletronico',
            'descricao': 'Celulares, computadores, TVs, eletrodomésticos',
            'categoria': 'perigoso',
            'cor_identificacao': '#FF4500',
            'palavras_chave': ['celular', 'computador', 'tv', 'eletronico', 'eletrodomestico']
        },
        {
            'nome': 'pilhas',
            'descricao': 'Pilhas e baterias de todos os tipos',
            'categoria': 'perigoso',
            'cor_identificacao': '#DC143C',
            'palavras_chave': ['pilha', 'bateria']
        }
    ]
    
    for material_data in materiais:
        material = TipoMaterial.query.filter_by(nome=material_data['nome']).first()
        if not material:
            material = TipoMaterial(**material_data)
            db.session.add(material)
    
    # Criar locais de descarte de exemplo - próximos às coordenadas do usuário
    # Coordenadas do usuário: -22.25786115600199, -45.70356490535835
    locais = [
        {
            'nome': 'Ecoponto Shopping Vale Sul',
            'endereco': 'Av. Dr. Nelson D\'Ávila, 425 - Vila Betânia',
            'latitude': -22.2580,
            'longitude': -45.7020,
            'telefone': '(12) 3922-1234',
            'email': 'ecoponto@valesul.com.br',
            'horarios': {
                'segunda': {'abertura': '10:00', 'fechamento': '22:00'},
                'terca': {'abertura': '10:00', 'fechamento': '22:00'},
                'quarta': {'abertura': '10:00', 'fechamento': '22:00'},
                'quinta': {'abertura': '10:00', 'fechamento': '22:00'},
                'sexta': {'abertura': '10:00', 'fechamento': '22:00'},
                'sabado': {'abertura': '10:00', 'fechamento': '22:00'},
                'domingo': {'abertura': '14:00', 'fechamento': '20:00'}
            }
        },
        {
            'nome': 'Supermercado Pão de Açúcar - Coleta Seletiva',
            'endereco': 'Av. Coronel José Soares Marcondes, 1000 - Centro',
            'latitude': -22.2565,
            'longitude': -45.7045,
            'telefone': '(12) 3923-4567',
            'email': 'sustentabilidade@paodeacucar.com.br',
            'horarios': {
                'segunda': {'abertura': '07:00', 'fechamento': '23:00'},
                'terca': {'abertura': '07:00', 'fechamento': '23:00'},
                'quarta': {'abertura': '07:00', 'fechamento': '23:00'},
                'quinta': {'abertura': '07:00', 'fechamento': '23:00'},
                'sexta': {'abertura': '07:00', 'fechamento': '23:00'},
                'sabado': {'abertura': '07:00', 'fechamento': '23:00'},
                'domingo': {'abertura': '08:00', 'fechamento': '22:00'}
            }
        },
        {
            'nome': 'Farmácia São João - Descarte de Medicamentos',
            'endereco': 'Rua Coronel Alfredo Flaquer, 180 - Centro',
            'latitude': -22.2590,
            'longitude': -45.7030,
            'telefone': '(12) 3924-7890',
            'email': 'descarte@farmaciasaojoao.com.br',
            'horarios': {
                'segunda': {'abertura': '08:00', 'fechamento': '20:00'},
                'terca': {'abertura': '08:00', 'fechamento': '20:00'},
                'quarta': {'abertura': '08:00', 'fechamento': '20:00'},
                'quinta': {'abertura': '08:00', 'fechamento': '20:00'},
                'sexta': {'abertura': '08:00', 'fechamento': '20:00'},
                'sabado': {'abertura': '08:00', 'fechamento': '18:00'},
                'domingo': {'abertura': '08:00', 'fechamento': '12:00'}
            }
        },
        {
            'nome': 'Posto Shell - Coleta de Óleo e Pilhas',
            'endereco': 'Av. Presidente Vargas, 850 - Jardim Aquarius',
            'latitude': -22.2550,
            'longitude': -45.7060,
            'telefone': '(12) 3925-1122',
            'email': 'sustentabilidade@shell.com.br',
            'horarios': {
                'segunda': {'abertura': '06:00', 'fechamento': '22:00'},
                'terca': {'abertura': '06:00', 'fechamento': '22:00'},
                'quarta': {'abertura': '06:00', 'fechamento': '22:00'},
                'quinta': {'abertura': '06:00', 'fechamento': '22:00'},
                'sexta': {'abertura': '06:00', 'fechamento': '22:00'},
                'sabado': {'abertura': '06:00', 'fechamento': '22:00'},
                'domingo': {'abertura': '07:00', 'fechamento': '21:00'}
            }
        },
        {
            'nome': 'Escola Municipal Prof. João Silva - Ecoponto',
            'endereco': 'Rua das Acácias, 456 - Vila Betânia',
            'latitude': -22.2600,
            'longitude': -45.7010,
            'telefone': '(12) 3926-3344',
            'email': 'ecoponto@escolajoaosilva.edu.br',
            'horarios': {
                'segunda': {'abertura': '07:00', 'fechamento': '17:00'},
                'terca': {'abertura': '07:00', 'fechamento': '17:00'},
                'quarta': {'abertura': '07:00', 'fechamento': '17:00'},
                'quinta': {'abertura': '07:00', 'fechamento': '17:00'},
                'sexta': {'abertura': '07:00', 'fechamento': '17:00'},
                'sabado': 'fechado',
                'domingo': 'fechado'
            }
        },
        {
            'nome': 'Banco do Brasil - Coleta de Eletrônicos',
            'endereco': 'Praça Coronel Fernando Prestes, 88 - Centro',
            'latitude': -22.2575,
            'longitude': -45.7040,
            'telefone': '(12) 3927-5566',
            'email': 'sustentabilidade@bb.com.br',
            'horarios': {
                'segunda': {'abertura': '10:00', 'fechamento': '16:00'},
                'terca': {'abertura': '10:00', 'fechamento': '16:00'},
                'quarta': {'abertura': '10:00', 'fechamento': '16:00'},
                'quinta': {'abertura': '10:00', 'fechamento': '16:00'},
                'sexta': {'abertura': '10:00', 'fechamento': '16:00'},
                'sabado': 'fechado',
                'domingo': 'fechado'
            }
        },
        {
            'nome': 'Parque Municipal - Compostagem',
            'endereco': 'Av. Engenheiro João Bertini, s/n - Vila Betânia',
            'latitude': -22.2620,
            'longitude': -45.7000,
            'telefone': '(12) 3928-7788',
            'email': 'parque@prefeitura.sp.gov.br',
            'horarios': {
                'segunda': {'abertura': '06:00', 'fechamento': '18:00'},
                'terca': {'abertura': '06:00', 'fechamento': '18:00'},
                'quarta': {'abertura': '06:00', 'fechamento': '18:00'},
                'quinta': {'abertura': '06:00', 'fechamento': '18:00'},
                'sexta': {'abertura': '06:00', 'fechamento': '18:00'},
                'sabado': {'abertura': '06:00', 'fechamento': '18:00'},
                'domingo': {'abertura': '06:00', 'fechamento': '18:00'}
            }
        },
        {
            'nome': 'Loja de Eletrônicos TechMax - Troca Solidária',
            'endereco': 'Rua Barão do Rio Branco, 234 - Centro',
            'latitude': -22.2585,
            'longitude': -45.7025,
            'telefone': '(12) 3929-9900',
            'email': 'trocasolidaria@techmax.com.br',
            'horarios': {
                'segunda': {'abertura': '09:00', 'fechamento': '19:00'},
                'terca': {'abertura': '09:00', 'fechamento': '19:00'},
                'quarta': {'abertura': '09:00', 'fechamento': '19:00'},
                'quinta': {'abertura': '09:00', 'fechamento': '19:00'},
                'sexta': {'abertura': '09:00', 'fechamento': '19:00'},
                'sabado': {'abertura': '09:00', 'fechamento': '17:00'},
                'domingo': 'fechado'
            }
        }
    ]
    
    for local_data in locais:
        local = LocalDescarte.query.filter_by(nome=local_data['nome']).first()
        if not local:
            local = LocalDescarte(**local_data)
            db.session.add(local)
    
    db.session.commit()
    
    # Associar materiais aos locais
    ecoponto_shopping = LocalDescarte.query.filter_by(nome='Ecoponto Shopping Vale Sul').first()
    supermercado = LocalDescarte.query.filter_by(nome='Supermercado Pão de Açúcar - Coleta Seletiva').first()
    farmacia = LocalDescarte.query.filter_by(nome='Farmácia São João - Descarte de Medicamentos').first()
    posto = LocalDescarte.query.filter_by(nome='Posto Shell - Coleta de Óleo e Pilhas').first()
    escola = LocalDescarte.query.filter_by(nome='Escola Municipal Prof. João Silva - Ecoponto').first()
    banco = LocalDescarte.query.filter_by(nome='Banco do Brasil - Coleta de Eletrônicos').first()
    parque = LocalDescarte.query.filter_by(nome='Parque Municipal - Compostagem').first()
    loja_eletronicos = LocalDescarte.query.filter_by(nome='Loja de Eletrônicos TechMax - Troca Solidária').first()
    
    # Obter materiais
    plastico = TipoMaterial.query.filter_by(nome='plastico').first()
    papel = TipoMaterial.query.filter_by(nome='papel').first()
    vidro = TipoMaterial.query.filter_by(nome='vidro').first()
    metal = TipoMaterial.query.filter_by(nome='metal').first()
    organico = TipoMaterial.query.filter_by(nome='organico').first()
    eletronico = TipoMaterial.query.filter_by(nome='eletronico').first()
    pilhas = TipoMaterial.query.filter_by(nome='pilhas').first()
    
    # Ecoponto Shopping - aceita todos os materiais recicláveis
    materiais_reciclaveis = [plastico, papel, vidro, metal]
    if ecoponto_shopping:
        for material in materiais_reciclaveis:
            if material:
                aceito = MaterialAceito.query.filter_by(
                    local_id=ecoponto_shopping.id, 
                    material_id=material.id
                ).first()
                if not aceito:
                    aceito = MaterialAceito(
                        local_id=ecoponto_shopping.id,
                        material_id=material.id,
                        observacoes='Aceito em bom estado, limpo e separado'
                    )
                    db.session.add(aceito)
    
    # Supermercado - aceita plástico, papel e vidro
    if supermercado:
        for material in [plastico, papel, vidro]:
            if material:
                aceito = MaterialAceito.query.filter_by(
                    local_id=supermercado.id,
                    material_id=material.id
                ).first()
                if not aceito:
                    aceito = MaterialAceito(
                        local_id=supermercado.id,
                        material_id=material.id,
                        observacoes='Limpo e separado por tipo'
                    )
                    db.session.add(aceito)
    
    # Farmácia - aceita apenas medicamentos (vamos usar categoria especial)
    # Por enquanto, vamos associar com pilhas como exemplo de material perigoso
    if farmacia and pilhas:
        aceito = MaterialAceito.query.filter_by(
            local_id=farmacia.id,
            material_id=pilhas.id
        ).first()
        if not aceito:
            aceito = MaterialAceito(
                local_id=farmacia.id,
                material_id=pilhas.id,
                observacoes='Medicamentos vencidos e pilhas'
            )
            db.session.add(aceito)
    
    # Posto - aceita pilhas e óleo (representado por metal)
    if posto:
        for material in [pilhas, metal]:
            if material:
                aceito = MaterialAceito.query.filter_by(
                    local_id=posto.id,
                    material_id=material.id
                ).first()
                if not aceito:
                    aceito = MaterialAceito(
                        local_id=posto.id,
                        material_id=material.id,
                        observacoes='Pilhas, baterias e óleo de cozinha usado'
                    )
                    db.session.add(aceito)
    
    # Escola - aceita papel e plástico
    if escola:
        for material in [papel, plastico]:
            if material:
                aceito = MaterialAceito.query.filter_by(
                    local_id=escola.id,
                    material_id=material.id
                ).first()
                if not aceito:
                    aceito = MaterialAceito(
                        local_id=escola.id,
                        material_id=material.id,
                        observacoes='Projeto educativo - papel e plástico limpos'
                    )
                    db.session.add(aceito)
    
    # Banco - aceita eletrônicos
    if banco and eletronico:
        aceito = MaterialAceito.query.filter_by(
            local_id=banco.id,
            material_id=eletronico.id
        ).first()
        if not aceito:
            aceito = MaterialAceito(
                local_id=banco.id,
                material_id=eletronico.id,
                observacoes='Equipamentos eletrônicos em geral'
            )
            db.session.add(aceito)
    
    # Parque - aceita orgânicos
    if parque and organico:
        aceito = MaterialAceito.query.filter_by(
            local_id=parque.id,
            material_id=organico.id
        ).first()
        if not aceito:
            aceito = MaterialAceito(
                local_id=parque.id,
                material_id=organico.id,
                observacoes='Restos orgânicos para compostagem'
            )
            db.session.add(aceito)
    
    # Loja de Eletrônicos - aceita eletrônicos e pilhas
    if loja_eletronicos:
        for material in [eletronico, pilhas]:
            if material:
                aceito = MaterialAceito.query.filter_by(
                    local_id=loja_eletronicos.id,
                    material_id=material.id
                ).first()
                if not aceito:
                    aceito = MaterialAceito(
                        local_id=loja_eletronicos.id,
                        material_id=material.id,
                        observacoes='Troca solidária - desconto na compra de novos produtos'
                    )
                    db.session.add(aceito)
    
    db.session.commit()
    print("Banco de dados inicializado com sucesso!")

if __name__ == '__main__':
    # Verificar se precisa inicializar o banco
    if not os.path.exists('descarte_certo.db'):
        with app.app_context():
            init_db()
    
    # Executar aplicação
    app.run(debug=True, host='0.0.0.0', port=5000)
