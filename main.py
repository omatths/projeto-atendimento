from cliente import ListaClientesAtivos, busca_binaria_clientes
from atendente import Atendente, buscar_atendente
from atendimento import GerenciadorAtendimento

def exibir_menu():
    print("\n" + "="*45)
    print("🏥 SISTEMA DE ATENDIMENTO E ANÁLISE CLINICA")
    print("="*45)
    print("1. Cadastrar Novo Cliente")
    print("2. Cadastrar Novo Atendente")
    print("3. Adicionar Cliente na Fila de Espera")
    print("4. Chamar Próximo Cliente")
    print("5. Finalizar Atendimento Atual")
    print("6. Desfazer Última Finalização (Pilha)")
    print("7. Buscar Cliente Rápido (Busca Binária por ID)")
    print("8. Remover Cliente Inativo (Lista Encadeada)")
    print("9. Exportar Relatório em CSV")
    print("0. Sair do Sistema")
    print("="*45)

def main():
    lista_encadeada = ListaClientesAtivos()
    gerenciador = GerenciadorAtendimento()
    
    # Vetores para as buscas e cadastros exigidos
    vetor_cadastro_clientes = [] 
    vetor_atendentes = []

    while True:
        exibir_menu()
        opcao = input("Escolha uma opção (0-9): ").strip()

        if opcao == "1":
            try:
                id_c = int(input("Digite o ID do cliente (Número inteiro): "))
                nome = input("Nome do cliente: ").strip()
                tel = input("Telefone: ").strip()
                prio_input = input("É atendimento prioritário? (S/N): ").strip().upper()
                prio = True if prio_input == "S" else False

                # Insere na Lista Encadeada (Clientes ativos)
                lista_encadeada.inserir(id_c, nome, tel, prio)
                # Insere no Vetor para busca binária e ordena por ID
                vetor_cadastro_clientes.append({"id": id_c, "nome": nome, "telefone": tel, "prioridade": prio})
                vetor_cadastro_clientes.sort(key=lambda x: x["id"]) # Mantém o vetor ordenado
                print(f"👍 Cliente {nome} cadastrado com sucesso!")
            except ValueError:
                print("❌ Erro: O ID deve ser um número inteiro válido.")

        elif opcao == "2":
            try:
                id_a = int(input("Digite o ID do atendente: "))
                nome = input("Nome do atendente: ").strip()
                novo_atendente = Atendente(id_a, nome)
                vetor_atendentes.append(novo_atendente)
                print(f"👔 Atendente {nome} cadastrado!")
            except ValueError:
                print("❌ Erro: Entrada inválida.")

        elif opcao == "3":
            try:
                id_c = int(input("Digite o ID do cliente para ir para a fila: "))
                # Usa a RECURSÃO da lista encadeada para achar o nó do cliente
                cliente_no = lista_encadeada.buscar_por_id_recursivo(lista_encadeada.head, id_c)
                if cliente_no:
                    gerenciador.entrar_na_fila(cliente_no)
                else:
                    print("❌ Cliente não encontrado no sistema.")
            except ValueError:
                print("❌ Digite um ID numérico válido.")

        elif opcao == "4":
            if not vetor_atendentes:
                print("⚠️ Cadastre pelo menos um atendente antes!")
                continue
            try:
                id_a = int(input("ID do atendente que vai chamar: "))
                atendente = buscar_atendente(vetor_atendentes, id_a)
                if atendente:
                    gerenciador.chamar_proximo(atendente)
                else:
                    print("❌ Atendente não encontrado.")
            except ValueError:
                print("❌ Entrada inválida.")

        elif opcao == "5":
            if not gerenciador.atendimento_atual:
                print("❌ Não há nenhum atendimento ativo para finalizar.")
                continue
            try:
                duracao = int(input("Duração do atendimento em minutos: "))
                gerenciador.finalizar_atendimento(duracao)
            except ValueError:
                print("❌ Digite uma duração válida.")

        elif opcao == "6":
            gerenciador.desfazer_ultima_finalizacao()

        elif opcao == "7":
            try:
                id_c = int(input("Digite o ID do cliente para busca rápida: "))
                res = busca_binaria_clientes(vetor_cadastro_clientes, id_c)
                if res:
                    print(f"🔍 [Encontrado via Busca Binária]: {res['nome']} | Tel: {res['telefone']}")
                else:
                    print("❌ Cliente não encontrado nesse ID.")
            except ValueError:
                print("❌ Entrada inválida.")

        elif opcao == "8":
            if gerenciador.atendimento_atual:
                print("⚠️ Não é permitido remover clientes enquanto houver atendimentos abertos!")
                continue
            try:
                id_c = int(input("ID do cliente inativo a remover: "))
                sucesso = lista_encadeada.remover(id_c)
                if sucesso:
                    # Remove também do vetor de buscas
                    vetor_cadastro_clientes = [c for c in vetor_cadastro_clientes if c["id"] != id_c]
                    print("🗑️ Cliente removido da lista de ativos.")
                else:
                    print("❌ ID não encontrado na lista encadeada.")
            except ValueError:
                print("❌ Entrada inválida.")

        elif opcao == "9":
            gerenciador.exportar_csv()

        elif opcao == "0":
            print("👋 Encerrando o sistema. Até mais!")
            break
        else:
            print("⚠️ Opção inválida! Digite um número de 0 a 9.")

if __name__ == "__main__":
    main()