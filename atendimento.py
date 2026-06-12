import datetime
import csv
from estruturas import FilaAtendimento, PilhaDesfazer

class GerenciadorAtendimento:
    def __init__(self):
        self.fila_comum = FilaAtendimento()
        self.fila_prioridade = FilaAtendimento()
        self.pilha_desfazer = PilhaDesfazer()
        self.historico_atendimentos = []  # Armazena todos os atendimentos finalizados
        self.atendimento_atual = None     # Guarda quem está sendo atendido agora

    def entrar_na_fila(self, cliente):
        """Regra de Negócio: Divide o cliente na fila certa"""
        if cliente.prioridade:
            self.fila_prioridade.enfileirar(cliente)
            print(f"📢 [ALERTA] Cliente prioritário {cliente.nome} entrou na fila!")
        else:
            self.fila_comum.enfileirar(cliente)
            print(f"✅ Cliente {cliente.nome} entrou na fila comum.")

    def chamar_proximo(self, atendente):
        """Regra de Negócio: Prioridade sempre na frente, mantendo a ordem de chegada"""
        if atendente.status == "Em Atendimento":
            print(f"❌ {atendente.nome} já está ocupado atendendo outro cliente!")
            return None

        # Verifica primeiro a fila de prioridade
        if not self.fila_prioridade.esta_vazia():
            cliente = self.fila_prioridade.desenfileirar()
        elif not self.fila_comum.esta_vazia():
            cliente = self.fila_comum.desenfileirar()
        else:
            print("📭 Ninguém nas filas de espera no momento.")
            return None

        atendente.status = "Em Atendimento"
        self.atendimento_atual = {
            "cliente": cliente,
            "atendente": atendente,
            "inicio": datetime.datetime.now()
        }
        print(f"🛎️ Atendente {atendente.nome} chamou o cliente {cliente.nome}!")
        return self.atendimento_atual

    def finalizar_atendimento(self, duracao_minutos):
        """Finaliza e joga na Pilha para caso o usuário queira desfazer - O(1)"""
        if not self.atendimento_atual:
            print("❌ Não há nenhum atendimento em andamento para ser finalizado!")
            return

        dados = self.atendimento_atual
        dados["duracao"] = duracao_minutos
        dados["data"] = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        dados["atendente"].status = "Disponível"

        # Salva no histórico definitivo e empilha na estrutura de desfazer
        self.historico_atendimentos.append(dados)
        self.pilha_desfazer.empilhar(dados)
        
        self.atendimento_atual = None
        print(f"✔️ Atendimento de {dados['cliente'].nome} finalizado com sucesso!")

    def desfazer_ultima_finalizacao(self):
        """Requisito Obrigatório de usar PILHA (Undo) - O(1)"""
        if self.pilha_desfazer.esta_vazia():
            print("❌ Nenhuma ação para desfazer!")
            return

        ultimo = self.pilha_desfazer.desempilhar()
        # Remove do histórico definitivo
        self.historico_atendimentos.remove(ultimo)
        
        # Devolve o cliente e o atendente ao estado anterior
        ultimo["atendente"].status = "Em Atendimento"
        self.atendimento_atual = {
            "cliente": ultimo["cliente"],
            "atendente": ultimo["atendente"],
            "inicio": ultimo["inicio"]
        }
        print(f"↩️ Desfeito! O atendimento de {ultimo['cliente'].nome} com {ultimo['atendente'].nome} voltou a ficar ATIVO.")

    def insertion_sort_por_duracao(self, lista):
        """Algoritmo de Ordenação obrigatório (Insertion Sort) - O(n²)"""
        for i in range(1, len(lista)):
            chave = lista[i]
            j = i - 1
            while j >= 0 and lista[j]["duracao"] < chave["duracao"]:  # Ordem decrescente
                lista[j + 1] = lista[j]
                j -= 1
            lista[j + 1] = chave
        return lista

    def exportar_csv(self):
        """Exporta relatórios em CSV"""
        if not self.historico_atendimentos:
            print("⚠️ Sem dados no histórico para exportar.")
            return

        with open('relatorio_atendimentos.csv', mode='w', newline='', encoding='utf-8') as arquivo:
            escritor = csv.writer(arquivo)
            escritor.writerow(['Data', 'Cliente', 'Atendente', 'Duração (min)'])
            for at in self.historico_atendimentos:
                escritor.writerow([at['data'], at['cliente'].nome, at['atendente'].nome, at['duracao']])
        print("💾 Arquivo 'relatorio_atendimentos.csv' gerado com sucesso!")