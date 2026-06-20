from datastructures.fila import Fila

class Livro:
    def __init__(self, isbn: str, titulo: str, autor: str, ano: int, quantidade: int):
        self.isbn = isbn.strip()
        self.titulo = titulo.strip().upper()
        self.autor = autor.strip()
        self.ano = int(ano)
        self.quantidade = int(quantidade)
        self.disponiveis = int(quantidade)
        self.fila_espera = Fila()

    def __str__(self):
        status = 'DISPONÍVEL' if self.disponiveis > 0 else 'INDISPONÍVEL'

        return (
            f'ISBN: {self.isbn:<22} | Título: {self.titulo:<38}'
            f'Autor:{self.autor:<22} | Ano: {self.ano}'
            f'Disp: {self.disponiveis}/{self.quantidade} | {status}'
        )