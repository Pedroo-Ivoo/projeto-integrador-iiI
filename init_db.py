from config import db 
from app import app  
from models.produto import Produto
from models.cliente import Cliente
from models.usuario import Usuario
from models.pedidos import Pedido
from models.historico_produto import HistoricoProduto
from models.contas_receber import ContasReceber

with app.app_context():
    db.drop_all()  # Cuidado: isso irá apagar todas as tabelas e dados existentes!
    print("Banco de dados limpo com sucesso!")
    db.create_all()
    print("Banco de dados criado com sucesso!")