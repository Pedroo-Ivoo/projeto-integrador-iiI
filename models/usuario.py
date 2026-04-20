from config import db

class Usuario(db.Model):
    id = db.Column(db.String(150), primary_key=True)
    usuario = db.Column(db.String(150), nullable=False)
    nome = db.Column(db.String(150), nullable=False)
    email = db.Column(db.String(150), nullable=False, unique=True)
    ativo = db.Column(db.Boolean, default=True, nullable=False)
    
     # Método para converter o objeto em dicionário, facilitando a serialização para JSON
    def to_dict(self):
            return {
                "id": self.id,
                "usuario": self.usuario,
                "nome": self.nome,
                "email": self.email,
                "ativo": self.ativo
            }
