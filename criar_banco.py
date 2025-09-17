from sistema_academia import database, app
from sistema_academia.models import Usuario, Exercicio, Treino, TreinoExercicio

with app.app_context():
    database.create_all()