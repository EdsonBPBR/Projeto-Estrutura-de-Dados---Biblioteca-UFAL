from models.livro import Livro

class NoLista:
    def __init__(self, livro: Livro):
        self.livro = livro
        self.prox = None

class ListaLivros:
    def __init__(self):
        self.head = None
        self.tamanho = 0

    def adicionar (self, livro:Livro):
        novo = NoLista(livro)
        novo.prox = self.head
        self.head = novo
        self.tamanho +=1

    def remover(self, isbn:str):
        if self.head is None:
            return False

        if self.head.livro.isbn == isbn:
            self.head = self.head.prox
            self.tamanho -= 1
            return True

        atual = self.head

        while atual.prox is not None:
            if atual.prox.livro.isbn == isbn:
                atual.prox = atual.prox.prox
                self.tamanho -= 1
                return True
            atual = atual.prox

        return False

    def buscar (self, isbn:str ):
        atual = self.head
        while atual is not None:
            if atual.livro.isbn == isbn:
                return atual.livro
            atual = atual.prox
        return None

    def listar_todos(self) -> list:

        resultado = []
        atual = self.head
        while atual is not None:
            resultado.append(atual.livro)
            atual = atual.prox
        return resultado