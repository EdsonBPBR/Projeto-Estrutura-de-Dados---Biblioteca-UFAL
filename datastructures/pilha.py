from models.op_emprestimo import Operacao

class NoPilha:
    def __init__(self, operacao: Operacao):
        self.operacao = operacao
        self.prox = None

class Pilha:
    def __init__(self):
        self.topo = None
        self.tamanho = 0

    def empilhar(self, operacao:Operacao):
        novo = NoPilha(operacao)
        novo.prox = self.topo
        self.topo = novo
        self.tamanho +=1 

    def desempilhar(self):
        if self.topo is None:
            return None
        operacao = self.topo.operacao
        self.topo = self.topo.prox
        self.tamanho -= 1
        return operacao

    def mostrar(self):
        if self.topo is None:
            print('Histórico vazio')
            return
        atual = self.topo
        pos = 1
        while atual is not None:
            print(f'{pos}: {atual.operacao}')
            atual = atual.prox
            pos += 1