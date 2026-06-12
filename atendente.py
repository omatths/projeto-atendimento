class Atendente:
    def __init__(self, id_atendente, nome):
        self.id = id_atendente
        self.nome = nome
        self.status = "Disponível"  # Disponível ou Em Atendimento

def buscar_atendente(vetor_atendentes, id_atendente):
    for at in vetor_atendentes:
        if at.id == id_atendente:
            return at
    return None