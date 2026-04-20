from flask import Flask
from routes.produtos import produtos_bp
from routes.clientes import clientes_bp
from routes.usuario import usuarios_bp
from routes.pedidos import pedidos_bp
from routes.historico import historico_bp 
from routes.contas import contas_bp
from dotenv import load_dotenv
import os
from config import db
import firebase_admin
from firebase_admin import credentials
load_dotenv()

#Credenciais para o Firebase
if not firebase_admin._apps:
    cred = credentials.Certificate("gerenciarvendas.json")
    firebase_admin.initialize_app(cred)
app = Flask(__name__)
app.register_blueprint(produtos_bp)
app.register_blueprint(clientes_bp)
app.register_blueprint(usuarios_bp)
app.register_blueprint(pedidos_bp)
app.register_blueprint(historico_bp)
app.register_blueprint(contas_bp)

#Banco de dados local para testes
POSTGRES_URI = os.getenv("DATABASE_URL_LOCAL")
# Verificações básicas para garantir que as variáveis do DB foram carregadas
if not POSTGRES_URI:
    raise ValueError("DATABASE_URL não definida! Verifique o arquivo .env ou variáveis de ambiente")
    
app.config["SQLALCHEMY_DATABASE_URI"] = POSTGRES_URI
db.init_app(app)

if __name__ == "__main__":
    app.run(debug=True) 
    