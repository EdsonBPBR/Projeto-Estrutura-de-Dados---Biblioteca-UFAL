from main_web import app
from flask import render_template, request, redirect, url_for, flash
from service.biblioteca import Biblioteca

bib = Biblioteca()

@app.route('/')
def raiz():
    return redirect(url_for('inicio'))

@app.route('/biblioteca')
def inicio():
    return render_template('inicio.html')

@app.route('/biblioteca/cadastrar_livro', methods = ['GET', 'POST'])
def cadastrar_livro():
    if request.method == "POST":
        # coletar os valores dos inputss, utiliza o 'name' com
        isbn = request.form.get('isbn')
        titulo = request.form.get('titulo')
        autor = request.form.get('autor')
        ano = request.form.get('ano')
        quantidade = request.form.get('quantidade')
        # perguntar aos homens porque tiram o atributo quantidade?
        
        if bib.cadastrar_livro(isbn, titulo, autor, ano, quantidade):
            flash("Livro cadastrado com sucesso!", "success")

        else:
            flash("Livro já cadastrado", "danger")

    return render_template('cadastrar_livro.html')