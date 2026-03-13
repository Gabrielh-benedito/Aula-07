# Instalar o sqlalchemy
#pip install sqlalchemy

#importar a biblioteca responsavel por criar a conexão com banco
from sqlalchemy import create_engine

#importa os tipos dedos das colunas do banco 
from sqlalchemy import Column, Integer, String, Float, Boolean

#Importa a classe base usada para criar os modelos orm
from sqlalchemy.orm import declarative_base

# Importa a ferramenta para criar sessões no banco 

from sqlalchemy.orm import sessionmaker


#Criar um classe base do orm 
Base = declarative_base()

# Classe = tabela no banco
# Atributo = coluna 
# Objeto = linha da tabela 

# Classe Produto representando a tabela do banco

class Produto(Base):
    #nome da tabela
    __tablename__ = "produtos"

    # criar coluna
    id = Column(Integer, primary_key=True)

    # coluna do nome 
    nome = Column(String(100))


    # coluna de preço
    preco = Column(Float)

    #coluna estoque
    estoque = Column(Integer)

    #coluna ATive ou Desativada

    ativo = Column(Boolean)

    #metodo construtor
    def __init__(self, nome, preco, ativo, estoque):
        self.nome = nome
        self.preco = preco
        self.ativo = ativo
        self.estoque = estoque
    #Função para exibir os valores
    
    def __repr__(self):
        return f"Produto (id={self.id} - nome={self.nome} - preço={self.preco} - estoque={self.estoque} - ativo?={self.ativo})"

#Criar conexão
# log do banco de dados para ativar = echo=True
engine = create_engine("sqlite:///estoque.db", echo=True)

#Criar as tabelas 

Base.metadata.create_all(engine)

#Criar uma fábrica de sessões
Session = sessionmaker(bind=engine)

#Criar um carrinho (sessão ativa no banco )

session = Session()

#Criar - Cadastrar
#Como criar um objeto
produto1 = Produto("Notebook", 2000, True, 50)
produto2= Produto("Computador", 20000, True, 550)
produto3= Produto("Teclado", 420, True, 8550)
produto4= Produto("Mouse", 623, True, 2550)
produto5= Produto("Cadeira Gamer", 1233, True, 1550)

# session.add(produto1)
# session.add(produto2)
# session.add(produto3)
# session.add(produto4)
# session.add(produto5)

#Salvar no Banco

session.commit()

#Buscar produtos - Listar

produtos = session.query(Produto).all()

# for produto in produtos:
#     print(produto) 

#Buscar/Filtrar apenas um unico produto

# buscar_produto = session.query(Produto).filter(Produto.id <= 10).all()
# print(buscar_produto)

#Buscar os produtos com estoque baixo
buscar_estoqueBaixo = session.query(Produto).filter(Produto.estoque <= 500).all()
# for p in buscar_estoqueBaixo:
#    print(p) 


#Buscar parcial - considerando letras maiúscula e minúsculas
buscar_parcial = session.query(Produto).filter(Produto.nome.like("%note%")).all()
# print(buscar_parcial)

#Buscar id ou nomes
buscar_produto2 = session.query(Produto).filter_by(id=4).first()
print(buscar_produto2)


#Top produtos com estoque baixo - limitando a busca
# DECRECENTE : top_produtos = session.query(Produto).order_by(Produto.estoque.desc()).all()
top_produtos2 = session.query(Produto).order_by(Produto.estoque).all()
# for p in top_produtos2:
#     print(p)

# Listando a quantidade de registro
top3_produtos = session.query(Produto).order_by(Produto.estoque.desc()).limit(3).all()
# for p in top3_produtos:
#     print(p)

# Contar registro
qtd = session.query(Produto).count()
# print(qtd)

# UPDATE = ATUALIZAR

buscar_produto_update = session.query(Produto).filter(Produto.id == 5).first()

#Atualizar um registro 
buscar_produto_update.nome = "Pc gamer gbl"

session.commit()


#DELETE = APAGAR

produto_remover = session.query(Produto).filter(Produto.id == 6).first()

session.delete(produto_remover)

session.commit()

