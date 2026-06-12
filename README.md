# 🏥 Sistema de Atendimento e Análise Clínica

Este projeto é um software completo de gerenciamento de atendimentos, desenvolvido como requisito para o **Projeto 2** da faculdade. O sistema gerencia o fluxo de clientes utilizando estruturas de dados avançadas para garantir a eficiência das operações.

## 🚀 Funcionalidades Principais

- **Cadastro de Clientes e Atendentes:** Organização em vetores e listas.
- **Filas de Atendimento:** Fila comum e fila de prioridade (clientes prioritários sempre têm preferência, respeitando a ordem de chegada).
- **Mecanismo de Desfazer (Undo):** Histórico baseado em uma estrutura de Pilha para reverter a última finalização de atendimento.
- **Remoção de Inativos:** Gerenciamento de clientes ativos por meio de uma Lista Encadeada.
- **Busca Rápida por ID:** Implementação de Busca Binária com performance aprimorada.
- **Relatórios:** Exportação do histórico de atendimentos diretamente para arquivos CSV.

---

## 📊 Estruturas de Dados & Complexidade (Big-O)

Para atender aos requisitos de performance e qualidade, o sistema adota as seguintes estruturas:

1. **Filas de Atendimento (Comum e Prioridade):** - *Estrutura:* Vetor simulando Fila (FIFO).
   - *Complexidade:* Inserção em $O(1)$ e remoção com `.pop(0)` em $O(n)$, assegurando a ordem estrita de chegada.

2. **Pilha de Desfazer (Undo):**
   - *Estrutura:* Pilha clássica (LIFO).
   - *Complexidade:* Empilhar e desempilhar operam em **$O(1)$**, permitindo reversões instantâneas na memória.

3. **Lista de Clientes Ativos:**
   - *Estrutura:* Lista Encadeada Simples.
   - *Complexidade:* Remoção de nós em $O(n)$. A busca na lista foi construída utilizando rotinas de **Recursão**.

4. **Busca Rápida por ID:**
   - *Estrutura:* Vetor mantido ordenado.
   - *Complexidade:* **$O(\log n)$** via algoritmo de **Busca Binária**, reduzindo drasticamente o tempo de resposta.

5. **Ordenação de Relatórios:**
   - *Algoritmo:* **Insertion Sort** ($O(n^2)$ no pior caso), ideal para a ordenação estável dos dados gerados.

---

## 💻 Como Executar o Projeto

1. Certifique-se de ter o **Python 3** instalado em sua máquina.
2. Certifique-se de que todos os arquivos (`main.py`, `estruturas.py`, `cliente.py`, `atendente.py`, `atendimento.py` e `README.md`) estão na mesma pasta.
3. Abra o terminal na pasta do projeto e execute:
   ```bash
   python main.py