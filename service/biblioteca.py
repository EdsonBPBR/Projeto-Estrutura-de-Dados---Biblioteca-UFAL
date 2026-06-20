from datastructures.lista import ListaLivros
from datastructures.pilha import Pilha
from datastructures.fila import Fila
from models.op_emprestimo import Operacao
from models.livro import Livro
from datastructures.arvore_avl import ArvoreAVL
from datastructures.tabela_hash import TabelaHash

class Biblioteca:
    def __init__(self):
        self.acervo = ListaLivros()
        self.indice_isbn = TabelaHash()
        self.arvore_titulos = ArvoreAVL()
        self.historico = Pilha()

    def cadastrar_livro(self, isbn: str, titulo: str, autor: str, ano: int, quantidade: int):
        if self.indice_isbn.buscar(isbn):
            print(f'ISBN: "{isbn}" já está cadastrado!')
            return False

        livro = Livro(isbn, titulo, autor, ano, quantidade)
        self.acervo.adicionar(livro)
        self.indice_isbn.inserir(livro)
        self.arvore_titulos.inserir(livro)

        print(f'\n "{livro.titulo}" cadastrado com sucesso')
        return True
    
    def remover_livro(self, isbn:str):
        livro = self.indice_isbn.buscar(isbn)
        if livro is None:
            return False, 'Livro não encontrado!'# tive que coloca ruma variável mensagem
        
        if livro.fila_espera.inicio is not None:
            print('\n Há usuários na fila de espera deste livro')
            print('Quer mesmo remover?', end='')
            resp = input('(s/n): ').strip().lower()
            if resp != 's':
                return False, 'Remoção cancelada!'
            
        self.acervo.remover(isbn)
        self.indice_isbn.remover(isbn)
        self.arvore_titulos.remover(livro.titulo)
        print(f'{livro.titulo} removido do sistema')
        return True, 'Sucesso'
    
    def buscar_por_isbn(self, isbn: str):
        livro = self.indice_isbn.buscar(isbn)

        if livro is None:
            return False, None, "Nenhum livro encontrado com esse ISBN."

        em_espera = livro.fila_espera.tamanho

        if em_espera:
            return True, livro, f"{em_espera} pessoa(s) na fila de espera."

        return True, livro, "Busca realizada com sucesso!"


    def listar_alfabetico(self) -> None:
        livros = self.arvore_titulos.em_ordem()
        if not livros:
            print("\n Acervo vazio.")
            return None

        return livros
        # print(f"'LIVROS EM ORDEM ALFABÉTICA'")

        # for i, livro in enumerate(livros, 1):
        #     s = "DISP" if livro.disponiveis > 0 else "INDIS"
        #     titulo = livro.titulo[:37]
        #     autor = livro.autor[:21]
        #     disp = f"{livro.disponiveis}/{livro.quantidade}"
        #     print(f"  {i:<4} {s:<3} {titulo:<38} {autor:<22} {livro.ano:<6} {disp}")


    def realizar_emprestimo(self, isbn: str, usuario: str):
        livro = self.indice_isbn.buscar(isbn)
        if livro is None:
            # print("\n Livro não encontrado.")
            return False, "Livro não encontrado."

        if livro.disponiveis > 0:
            livro.disponiveis -= 1
            op = Operacao(isbn, livro.titulo, usuario)
            self.historico.empilhar(op)
            # print(f"\n Empréstimo realizado!")
            # print(f"      '{livro.titulo}' → {usuario}")
            # print(f"      Exemplares restantes: {livro.disponiveis}/{livro.quantidade}")
            return True, f"Empréstimo realizado! Exemplares restantes: {livro.disponiveis}/{livro.quantidade}"
        
        else:
            livro.fila_espera.enfileirar(usuario)
            pos = livro.fila_espera.tamanho
            # print(f"\n Sem exemplares disponíveis.")
            # print(f"      {usuario} entrou na fila de espera. Posição: {pos}º")
            return False, f"Sem exemplares disponíveis. {usuario} entrou na fila de espera. Posição: {pos}º"


    def realizar_devolucao(self, isbn: str):

        livro = self.indice_isbn.buscar(isbn)
        if livro is None:
            # print("\n Livro não encontrado.")
            return False, "Livro não encontrado"

        if livro.disponiveis >= livro.quantidade:
            # print("\n Todos os exemplares já estão disponíveis.")
            return False, "Todos os exemplares já estão disponíveis."

        livro.disponiveis += 1
        # print(f"\n Devolução de '{livro.titulo}' registrada.")

        if livro.fila_espera.inicio is not None:
            proximo = livro.fila_espera.desenfileirar()
            livro.disponiveis -= 1
            op = Operacao(isbn, livro.titulo, proximo)
            self.historico.empilhar(op)
            # print(f"Exemplar emprestado automaticamente para {proximo} (1º da fila).")
            return True, f"Exemplar emprestado automaticamente para {proximo} (1º da fila)."

        return True, f"Devolução de '{livro.titulo}' registrada."


    def ver_fila_espera(self, isbn: str):
        livro = self.indice_isbn.buscar(isbn)

        if livro is None:
            return False, None, None, "Livro não encontrado."

        return True, livro, livro.fila_espera, "Fila consultada com sucesso."

    def desfazer_emprestimo(self) -> bool:

        op = self.historico.desempilhar()
        if op is None:
            print("\n Nenhum empréstimo no histórico para desfazer.")
            return False

        livro = self.indice_isbn.buscar(op.isbn)
        if livro and livro.disponiveis < livro.quantidade:
            livro.disponiveis += 1

        print(f"\n Empréstimo desfeito!")
        print(f" '{op.titulo}' de {op.usuario} foi cancelado.")
        if livro:
            print(f"      Exemplares disponíveis: {livro.disponiveis}/{livro.quantidade}")
        
        return True

 

    def ver_historico(self) -> None:
        print(f"\n  Histórico de empréstimos ({self.historico.tamanho} registro(s)):")
        self.historico.mostrar()


    def gerar_relatorio(self) -> None:
        livros = self.acervo.listar_todos()
        total_titulos = len(livros)
        total_exempl = sum(l.quantidade for l in livros)
        total_disp = sum(l.disponiveis for l in livros)
        total_empr = total_exempl - total_disp
        total_espera = sum(l.fila_espera.tamanho for l in livros)

        sep = "═" * 78
        print(f"\n  {sep}")
        print(f"  {'RELATÓRIO GERAL DO ACERVO':^78}")
        print(f"  {sep}")
        print(f"  Títulos cadastrados  : {total_titulos}")
        print(f"  Total de exemplares  : {total_exempl}")
        print(f"  Disponíveis          : {total_disp}")
        print(f"  Emprestados          : {total_empr}")
        print(f"  Usuários em espera   : {total_espera}")
        print(f"  Registros no histórico : {self.historico.tamanho}")

        if livros:
            print(f"\n  {'─'*78}")
            print(f"  {'TÍTULO':<40} {'DISP':>6}  {'FILA':>6}")
            print(f"  {'─'*40} {'─'*6}  {'─'*6}")
            for livro in livros:
                disp = f"{livro.disponiveis}/{livro.quantidade}"
                espera = livro.fila_espera.tamanho
                fila_str = str(espera) if espera > 0 else "  —"
                titulo_curto = livro.titulo[:39]
                print(f"  {titulo_curto:<40} {disp:>6}  {fila_str:>6}")

        print(f"  {sep}")
