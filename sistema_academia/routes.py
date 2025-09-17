from sistema_academia import app, database, bcrypt
from flask import render_template, url_for, flash, redirect, request
from flask_login import login_required, current_user, login_user, logout_user
from sistema_academia.forms import FormLogin, FormCriarConta, FormEditarPerfil, FormExercicio, FormTreino, FormTreinoExercicios
from sistema_academia.models import Usuario, Exercicio, Treino


@app.route("/")
def homepage():
    return render_template("homepage.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    form_login = FormLogin()
    if form_login.validate_on_submit():
        usuario = Usuario.query.filter_by(email=form_login.email.data).first()

        if usuario and bcrypt.check_password_hash(usuario.senha, form_login.senha.data):
            login_user(usuario, remember=True)
            flash("Login realizado com sucesso!", "success")
            return redirect(url_for("perfil", id_usuario=usuario.id))

        # 🔴 encerra aqui se der erro
        flash("Email ou senha incorretos.", "danger")
        return redirect(url_for("login"))  # volta pro login e não acumula mensagens

    return render_template("login.html", form=form_login)




@app.route("/criar_conta", methods=["GET", "POST"])
def criar_conta():
    form_criarconta = FormCriarConta()
    if form_criarconta.validate_on_submit():
        senha = bcrypt.generate_password_hash(form_criarconta.senha.data).decode("utf-8")
        usuario = Usuario(
            nome=form_criarconta.nome.data,  
            email=form_criarconta.email.data,
            senha=senha
        )
        database.session.add(usuario)
        database.session.commit()
        login_user(usuario, remember=True)
        flash("Conta criada e login realizado com sucesso!", "success")

        return redirect(url_for("perfil", id_usuario=usuario.id))  
    return render_template("criar_conta.html", form=form_criarconta)



@app.route("/perfil/<int:id_usuario>")
@login_required
def perfil(id_usuario):
    # Busca o usuário (você já deve ter essa lógica)
    usuario = Usuario.query.get_or_404(id_usuario)
    
    # Você pode adicionar uma verificação para garantir que o usuário logado é o dono do perfil
    if usuario != current_user:
        flash("Você só pode ver o seu próprio perfil.", "danger")
        return redirect(url_for('perfil', id_usuario=current_user.id))

    # Passa apenas as informações do usuário para o template
    return render_template("perfil.html", usuario=usuario)
 


@app.route("/logout")
@login_required
def logout():
    logout_user()
    return redirect(url_for("homepage"))



@app.route("/editar_perfil", methods=["GET", "POST"])
@login_required
def editar_perfil():
    form = FormEditarPerfil()

    if form.validate_on_submit():
        current_user.nome = form.nome.data
        current_user.email = form.email.data

        if form.senha.data:  
            current_user.senha = bcrypt.generate_password_hash(form.senha.data).decode("utf-8")

        database.session.commit()
        flash("Perfil atualizado com sucesso!", "success")
        return redirect(url_for("perfil", id_usuario=current_user.id))

    
    elif request.method == "GET":
        form.nome.data = current_user.nome
        form.email.data = current_user.email

    return render_template("editar_perfil.html", form=form)



@app.route("/excluir_conta", methods=["GET", "POST"])
@login_required
def excluir_conta():
    if request.method == "POST":
        usuario_id = current_user.id
        database.session.delete(current_user)
        database.session.commit()
        logout_user()
        flash("Sua conta foi excluída com sucesso.", "success")
        return redirect(url_for("homepage"))

    return render_template("excluir_conta.html")

@app.route("/exercicios")
@login_required
def listar_exercicios():
    exercicios = Exercicio.query.all()
    return render_template("listar_exercicios.html", exercicios=exercicios)

# Criar exercício
@app.route("/exercicio/novo", methods=["GET", "POST"])
@login_required
def novo_exercicio():
    form = FormExercicio()
    if form.validate_on_submit():
        exercicio = Exercicio(
            nome=form.nome.data,
            grupo_muscular=form.grupo_muscular.data,
            descricao=form.descricao.data
        )
        database.session.add(exercicio)
        database.session.commit()
        flash("Exercício cadastrado com sucesso!", "success")
        return redirect(url_for("listar_exercicios"))
    return render_template("exercicio_form.html", form=form, titulo="Novo Exercício")

# Editar exercício
@app.route("/exercicio/<int:id>/editar", methods=["GET", "POST"])
@login_required
def editar_exercicio(id):
    exercicio = Exercicio.query.get_or_404(id)
    form = FormExercicio()

    if form.validate_on_submit():
        exercicio.nome = form.nome.data
        exercicio.grupo_muscular = form.grupo_muscular.data
        exercicio.descricao = form.descricao.data
        database.session.commit()
        flash("Exercício atualizado com sucesso!", "success")
        return redirect(url_for("listar_exercicios"))

    elif request.method == "GET":
        form.nome.data = exercicio.nome
        form.grupo_muscular.data = exercicio.grupo_muscular
        form.descricao.data = exercicio.descricao

    return render_template("exercicio_form.html", form=form, titulo="Editar Exercício")

# Excluir exercício
@app.route("/exercicio/<int:id>/excluir", methods=["POST"])
@login_required
def excluir_exercicio(id):
    exercicio = Exercicio.query.get_or_404(id)
    database.session.delete(exercicio)
    database.session.commit()
    flash("Exercício excluído com sucesso!", "success")
    return redirect(url_for("listar_exercicios"))


# Listar treinos
@app.route("/treinos")
@login_required
def listar_treinos():
    treinos = Treino.query.filter_by(usuario_id=current_user.id).all()
    return render_template("listar_treinos.html", treinos=treinos)

# Criar treino
@app.route("/treino/novo", methods=["GET", "POST"])
@login_required
def novo_treino():
    form = FormTreino()
    if form.validate_on_submit():
        treino = Treino(
            nome=form.nome.data,
            usuario_id=current_user.id
        )
        database.session.add(treino)
        database.session.commit()
        flash("Treino criado com sucesso!", "success")
        return redirect(url_for("listar_treinos"))
    return render_template("treino_form.html", form=form, titulo="Novo Treino")

# Excluir treino
@app.route("/treino/<int:id>/excluir", methods=["POST"])
@login_required
def excluir_treino(id):
    treino = Treino.query.get_or_404(id)
    if treino.usuario_id != current_user.id:  # segurança
        flash("Você não pode excluir este treino.", "danger")
        return redirect(url_for("listar_treinos"))

    database.session.delete(treino)
    database.session.commit()
    flash("Treino excluído com sucesso!", "success")
    return redirect(url_for("listar_treinos"))


@app.route("/treino/<int:id>/editar", methods=["GET", "POST"])
@login_required
def editar_treino(id):
    treino = Treino.query.get_or_404(id)

    if treino.usuario_id != current_user.id:
        flash("Você não pode editar este treino.", "danger")
        return redirect(url_for("listar_treinos"))

    form = FormTreinoExercicios()

    # Carregar todos os exercícios disponíveis como opções
    form.exercicios.choices = [(e.id, e.nome) for e in Exercicio.query.all()]

    if request.method == "POST":
        # IDs que o usuário marcou no formulário
        exercicios_ids = request.form.getlist("exercicios")
        treino.exercicios = [Exercicio.query.get(int(e_id)) for e_id in exercicios_ids]
        database.session.commit()
        flash("Exercícios do treino atualizados com sucesso!", "success")
        return redirect(url_for("listar_treinos"))

    elif request.method == "GET":
        # Pré-seleciona os exercícios já vinculados ao treino
        form.exercicios.data = [e.id for e in treino.exercicios]

    return render_template("treino_exercicios.html", form=form, treino=treino)
