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
    devolucao, mensagem = None, None

    if request.method == 'POST':
        isbn = request.form.get('isbn')
        
        devolucao, mensagem = bib.realizar_devolucao(isbn)
        if devolucao:
            flash(f"{mensagem}", "success")
        else:
            flash(f"{mensagem}", "danger")

    return render_template('devolucao.html')

@app.route('/biblioteca/movimentacoes/fila_espera', methods=['GET', 'POST'])
def fila_espera():
    livro = None
    fila = None

    if request.method == 'POST':
        isbn = request.form.get('isbn')

        if not isbn:
            flash('Informe o ISBN para consultar a fila.', 'warning')
        else:
            sucesso, livro, fila, mensagem = bib.ver_fila_espera(isbn)

            if sucesso:
                if fila.tamanho > 0:
                    flash(mensagem, 'success')
                else:
                    flash('Este livro não possui pessoas na fila de espera.', 'info')
            else:
                flash(mensagem, 'danger')

    return render_template(
        'fila_espera.html',
        livro=livro,
        fila=fila
    )

@app.route('/biblioteca/movimentacoes/desfazer_ultimo_emprestimo', methods = ['POST'])
def desfazer_ultimo_emprestimo():
    desfeito = bib.desfazer_emprestimo()

    if desfeito:
        flash('Último empréstimo desfeito com sucesso.', 'success')
    else:
        flash('Nenhum empréstimo encontrado no histórico para desfazer.', 'warning')

    return redirect(url_for('inicio'))

@app.route('/biblioteca/relatorio')
def relatorio():
    livros = bib.acervo.listar_todos()

    total_titulos = 0
    total_exemplares = 0
    total_disponiveis = 0
    total_espera = 0

    for livro in livros:
        total_titulos += 1
        total_exemplares += livro.quantidade
        total_disponiveis += livro.disponiveis
        total_espera += livro.fila_espera.tamanho

    total_emprestados = total_exemplares - total_disponiveis
    total_historico = bib.historico.tamanho

    return render_template(
        'relatorio.html',
        livros=livros,
        total_titulos=total_titulos,
        total_exemplares=total_exemplares,
        total_disponiveis=total_disponiveis,
        total_emprestados=total_emprestados,
        total_espera=total_espera,
        total_historico=total_historico
    )