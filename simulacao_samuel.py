# Trabalho AP2 - Implementacao Pratica
# Aluno: Samuel Brito da Silva
# Algoritmo de Lamport para Ordenacao de Eventos

class Agente:
    def __init__(self, nome):
        self.nome = nome
        self.contador_tempo = 0  # Relogio logico inicial

    def realizar_acao_local(self):
        """
        Incrementa o relogio para representar processamento interno.
        """
        self.contador_tempo += 1
        print(f"[{self.nome}] Acao interna executada. Relogio atual: {self.contador_tempo}")

    def enviar_pacote(self, destino):
        """
        Atualiza relogio e anexa o timestamp na mensagem de saida.
        """
        self.contador_tempo += 1
        ts_envio = self.contador_tempo
        print(f"[{self.nome}] >> Enviando para {destino} | Timestamp: {ts_envio} (Local: {self.contador_tempo})")
        return ts_envio

    def receber_pacote(self, origem, ts_recebido):
        """
        Sincroniza o relogio local com o timestamp recebido (max + 1).
        """
        print(f"[{self.nome}] << Recebido de {origem} com TS: {ts_recebido}. (Local era: {self.contador_tempo})", end="")
        
        # Logica de Lamport: pega o maior valor entre o local e o recebido
        maior_valor = max(self.contador_tempo, ts_recebido)
        
        # Incrementa 1 apos sincronizar
        self.contador_tempo = maior_valor + 1
        
        print(f" -> Atualizado para: {self.contador_tempo}")

# --- Execucao do Cenario ---
def main():
    print("=== Iniciando Simulacao de Lamport (Samuel Brito) ===\n")

    # Criando as instancias dos processos
    proc_A = Agente("P1")
    proc_B = Agente("P2")
    proc_C = Agente("P3")

    # Sequencia de execucao conforme roteiro:
    
    # 1. P1 faz evento local
    proc_A.realizar_acao_local()

    # 2. P2 manda para P3
    msg_transitoria = proc_B.enviar_pacote("P3")

    # 3. P3 recebe de P2
    proc_C.receber_pacote("P2", msg_transitoria)

    # 4. P1 manda para P2
    msg_transitoria_2 = proc_A.enviar_pacote("P2")

    # 5. P3 faz evento local
    proc_C.realizar_acao_local()

    # 6. P2 recebe de P1
    proc_B.receber_pacote("P1", msg_transitoria_2)

    # 7. P2 responde para P1
    msg_transitoria_3 = proc_B.enviar_pacote("P1")

    # 8. P1 recebe a resposta de P2
    proc_A.receber_pacote("P2", msg_transitoria_3)

    print("\n=== Status Final dos Relogios ===")
    print(f"Agente P1: {proc_A.contador_tempo}")
    print(f"Agente P2: {proc_B.contador_tempo}")
    print(f"Agente P3: {proc_C.contador_tempo}")

if __name__ == "__main__":
    main()