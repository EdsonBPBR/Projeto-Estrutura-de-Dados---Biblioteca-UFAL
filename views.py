from main_web import app
from flask import render_template, request, redirect, url_for, flash
from service.biblioteca import Biblioteca

"""
É válido resaltar que, utilizando o flask, para funcionalidades específicas da biblioteca no que tange ao tratamento de requisições e travessia dos dados é necessário utilizar estruturas que a documentação informa.
"""

bib = Biblioteca()

@app.route('/')
def raiz():
    return redirect(url_for('inicio'))

@app.route('/biblioteca')
def inicio():
    return render_template('inicio.html')

@app.route('/biblioteca/livros/cadastrar_livro', methods = ['GET', 'POST'])
def cadastrar_livro():
    if request.method == "POST":
        # coletar os valores dos inputss, utiliza o 'name'
        isbn = request.form.get('isbn')
        titulo = request.form.get('titulo')
        autor = request.form.get('autor')
        ano = request.form.get('ano')
        quantidade = request.form.get('quantidade')
        # perguntar aos homens porque tiram o atributo quantidade
        
        if bib.cadastrar_livro(isbn, titulo, autor, ano, quantidade):
            flash("Livro cadastrado com sucesso!", "success")

        else:
            flash("Livro já cadastrado", "danger")

    return render_template('cadastrar_livro.html')

@app.route('/biblioteca/livros/remover_livro', methods = ['GET', 'POST'])
def remover_livro():
    if request.method == 'POST':
        isbn = request.form.get('isbn')
        
        operacao, mensagem = bib.remover_livro(isbn)

        if operacao:
            flash('Livro removido!', 'success')
        else:
            flash(f'Não foi possível concluir a operação: {mensagem}', 'danger')
        
    return render_template('remover_livro.html')

@app.route('/biblioteca/livros/buscar_livro', methods=['GET', 'POST'])
def buscar_livro():
    livro = None

    if request.method == 'POST':
        isbn = request.form.get('isbn')

        if not isbn:
            flash('Informe um ISBN para realizar a busca.', 'warning')
        else:
            cadastrado, livro, mensagem = bib.buscar_por_isbn(isbn)

            if cadastrado:
                flash(mensagem, 'success')
            else:
                flash(mensagem, 'danger')

    return render_template('buscar_livro.html', livro=livro)

@app.route('/biblioteca/livros/listar_livros')
def listar_livros():
    livros = bib.listar_alfabetico()

    return render_template('listar_livros.html', livros=livros)

@app.route('/biblioteca/movimentacoes/emprestimo', methods = ['GET','POST'])
def emprestimo():
    emprestimo, mensagem = None, None

    if request.method == 'POST':
        isbn = request.form.get('isbn')
        usuario = request.form.get('usuario')
        emprestimo, mensagem = bib.realizar_emprestimo(isbn, usuario)

        if emprestimo:
            flash(f"{mensagem}", "success")
        else:
            flash(f"{mensagem}", "danger")

    return render_template('emprestimo.html')

@app.route('/biblioteca/movimentacoes/devolucao', methods = ['GET','POST'])
def devolucao():
    # devolucao, mensagem = None, None

    if request.method == 'POST':
        isbn = request.form.get('isbn')

        print(isbn)

    return render_template('devolucao.html')