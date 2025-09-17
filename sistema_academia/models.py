# criando as classes do banco de dados 
from sistema_academia import database, login_manager
from flask_login import UserMixin

@login_manager.user_loader
def load_usuario(id_usuario):
    return Usuario.query.get(int(id_usuario))


class Usuario(database.Model, UserMixin):
    id = database.Column(database.Integer, primary_key=True)
    nome = database.Column(database.String(100), nullable=False)
    email = database.Column(database.String(100), nullable=False, unique=True)
    senha = database.Column(database.String(200), nullable=False,)

     
    def __repr__(self):
        return f'<Usuario {self.nome}>'


class Exercicio(database.Model):
    id = database.Column(database.Integer, primary_key=True)
    nome = database.Column(database.String(100), nullable=False)
    grupo_muscular = database.Column(database.String(200), nullable=False)
    descricao = database.Column(database.Text, nullable=False)

    def __repr__(self):
        return f'<Exercicio {self.nome}>'
    

class TreinoExercicio(database.Model):
    treino_id = database.Column(database.Integer, database.ForeignKey('treino.id'), primary_key=True)
    exercicio_id = database.Column(database.Integer, database.ForeignKey('exercicio.id'), primary_key=True)

    def __repr__(self):
        return f'<TreinoExercicio treino={self.treino_id}, exercicio={self.exercicio_id}>'
    


class Treino(database.Model):
    id = database.Column(database.Integer, primary_key=True)
    nome = database.Column(database.String(100), nullable=False)
    usuario_id = database.Column(database.Integer, database.ForeignKey('usuario.id'), nullable=False)
    exercicios = database.relationship("Exercicio", secondary="treino_exercicio", backref="treinos")

    def __repr__(self):
        return f'<Treino {self.nome}>'

   
        