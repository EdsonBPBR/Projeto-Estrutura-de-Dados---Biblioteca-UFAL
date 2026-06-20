from models.livro import Livro


class NoHash:

    def __init__(self, isbn: str, livro: Livro):
        self.isbn = isbn
        self.livro = livro
        self.prox = None 

class TabelaHash:

    TAMANHO = 97

    def __init__(self):
        self.tabela = [None] * self.TAMANHO
        self.total = 0
        self.colisoes = 0 

    def _hash(self, isbn: str) -> int:

        total = 0
        for i, char in enumerate(isbn):
            total += ord(char) * (i + 1)
        return total % self.TAMANHO

    def inserir(self, livro: Livro) -> None:
        indice = self._hash(livro.isbn)
        novo = NoHash(livro.isbn, livro)

        if self.tabela[indice] is not None:
            self.colisoes += 1
        novo.prox = self.tabela[indice]
        self.tabela[indice] = novo
        self.total += 1

    def buscar(self, isbn: str) -> Livro | None:
        indice = self._hash(isbn)
        atual = self.tabela[indice]
        while atual is not None:
            if atual.isbn == isbn:
                return atual.livro
            atual = atual.prox

        return None

    def remover(self, isbn: str) -> bool:
        indice = self._hash(isbn)
        if self.tabela[indice] is None:
            return False
        
        if self.tabela[indice].isbn == isbn:
            self.tabela[indice] = self.tabela[indice].prox
            self.total -= 1
            return True

        atual = self.tabela[indice]
        while atual.prox is not None:
            if atual.prox.isbn == isbn:
                atual.prox = atual.prox.prox
                self.total -= 1
                return True
            atual = atual.prox

        return False