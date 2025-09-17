from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField, TextAreaField, SelectMultipleField
from wtforms.validators import DataRequired, Email, EqualTo, Length, ValidationError, Optional
from sistema_academia.models import Usuario

class FormLogin(FlaskForm):
    email = StringField("Email", validators = [DataRequired(), Email()])
    senha = PasswordField("Senha", validators=[DataRequired()])
    botao_confirmaçao = SubmitField("Fazer login")
    

class FormCriarConta(FlaskForm):
    email = StringField("Email",validators=[DataRequired(),Email()])
    nome = StringField("Nome", validators=[DataRequired()])
    senha = PasswordField("Senha", validators=[DataRequired(),Length(6,20)])
    confirmar_senha = PasswordField("Confirmaçao de Senha", validators=[DataRequired(), EqualTo("senha")])
    botao_confirmaçao = SubmitField("Criar Conta")


    def validate_email(self, email):
        usuario = Usuario.query.filter_by(email=email.data).first()
        if usuario:
            raise ValidationError("Email ja cadastrato")
        

class FormEditarPerfil(FlaskForm):
    nome = StringField("Nome", validators=[DataRequired()])
    email = StringField("Email", validators=[DataRequired(), Email()])
    senha = PasswordField("Nova Senha", validators=[Optional(), Length(6, 20)])
    confirmar_senha = PasswordField("Confirmar Nova Senha", validators=[EqualTo("senha")])
    botao_confirmar = SubmitField("Salvar alterações")


class FormExercicio(FlaskForm):
    nome = StringField("Nome", validators=[DataRequired()])
    grupo_muscular = StringField("Grupo Muscular", validators=[DataRequired()])
    descricao = TextAreaField("Descrição", validators=[DataRequired()])
    botao_confirmar = SubmitField("Salvar")


class FormTreino(FlaskForm):
    nome = StringField("Nome do Treino", validators=[DataRequired()])
    botao_confirmar = SubmitField("Salvar")
        
class FormTreinoExercicios(FlaskForm):
    exercicios = SelectMultipleField("Exercícios", coerce=int, validators=[DataRequired()])
    botao_confirmar = SubmitField("Salvar Exercícios")