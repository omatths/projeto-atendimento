import datetime

class FilaAtendimento:
    """Fila comum para atendimento (FIFO)"""
    def __init__(self):
        self.itens = []

    def enfileirar(self, cliente):
        self.itens.append(cliente)

    def desenfileirar(self):
        if not self.esta_vazia():
            return self.itens.pop(0) # O(n) no vetor do Python, mas funciona como Fila
        return None

    def esta_vazia(self):
        return len(self.itens) == 0

    def tamanho(self):
        return len(self.itens)


class PilhaDesfazer:
    """Pilha para registrar e desfazer a última finalização de atendimento (LIFO)"""
    def __init__(self):
        self.itens = []

    def empilhar(self, acao):
        self.itens.append(acao)

    def desempilhar(self):
        if not self.esta_vazia():
            return self.itens.pop()
        return None

    def esta_vazia(self):
        return len(self.itens) == 0