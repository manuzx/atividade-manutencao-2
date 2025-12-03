# ==============================================================================
# SENAI - MANUTENÇÃO DE SISTEMAS
# ARQUIVO: financeiro.py
# TICKET #102: Erro no Cálculo de Juros (Manutenção Corretiva)
# DESCRIÇÃO: Clientes reclamando que pagamentos à vista estão com juros.
# ==============================================================================

class ProcessadorPagamento:
    def __init__(self):
        self.taxa_juros_diaria = 0.01  # 1% ao dia
        self.taxa_fixa_credito = 0.05  # 5% taxa fixa para cartão de crédito

    def calcular_valor_final(self, valor_original, tipo_pagamento, dias_atraso=0):
        """
        Calcula o valor final da transação.
        Recebe: valor, tipo ('vista', 'credito', 'boleto'), dias de atraso.
        """
        
        # --- [ZONA DE ERRO IDENTIFICADA] ---
        # A lógica abaixo está aplicando juros baseados no atraso para TODOS os casos,
        # sem verificar se o pagamento é à vista ou se realmente houve atraso de forma correta
        # para isenção.
        
        # BUG: O sistema calcula juros compostos mesmo se for 'vista' se houver flag de atraso
        # ou, pior, está aplicando uma lógica padrão que afeta o valor base incorretamente.
        


        juros = 0
        multa = 0
        
        if dias_atraso > 0:
            juros = valor_original * ((1 + self.taxa_juros_diaria) ** dias_atraso) - valor_original
        
        if tipo_pagamento == 'vista':
            valor_total = valor_original
            return round(valor_total, 2)

        if tipo_pagamento == 'credito':
            multa = valor_original * self.taxa_fixa_credito

        valor_total = valor_original + juros + multa
        
        return round(valor_total, 2)


# ==============================================================================
# ÁREA DE TESTES (SIMULAÇÃO)
# Não altere o código abaixo, ele serve para validar sua correção.
# ==============================================================================

def executar_testes():
    sistema = ProcessadorPagamento()

    print("--- INICIANDO DIAGNÓSTICO DO TICKET #102 ---")
    print(f"{'CENÁRIO':<30} | {'VALOR ORIG.':<12} | {'ESPERADO':<10} | {'OBTIDO':<10} | {'STATUS'}")
    print("-" * 85)

    # CASO 1: Pagamento à Vista (Onde o erro acontece)
    # Cenário: Cliente paga R$ 100,00 à vista. Deveria ser R$ 100,00.
    # Mas o sistema está processando algo errado (simulando um atraso sistêmico ou erro de lógica).
    # Nota: Vamos simular que o sistema registrou 5 dias de 'atraso' indevido no processamento,
    # mas como é 'vista', não deveria cobrar juros.
    val_1 = sistema.calcular_valor_final(100.00, 'vista', dias_atraso=5)
    esperado_1 = 100.00
    status_1 = "PASSOU" if val_1 == esperado_1 else "FALHOU (BUG)"

    print(f"{'Pgto à Vista (c/ erro data)':<30} | R$ {100.00:<9} | R$ {esperado_1:<7} | R$ {val_1:<7} | {status_1}")

    # CASO 2: Pagamento Crédito (Comportamento Normal)
    val_2 = sistema.calcular_valor_final(100.00, 'credito', dias_atraso=0)
    esperado_2 = 105.00 # 100 + 5% taxa
    status_2 = "PASSOU" if val_2 == esperado_2 else "FALHOU"

    print(f"{'Pgto Crédito (Sem atraso)':<30} | R$ {100.00:<9} | R$ {esperado_2:<7} | R$ {val_2:<7} | {status_2}")

    print("-" * 85)
    
    if status_1 == "FALHOU (BUG)":
        print("\n[!] ALERTA: O Ticket #102 ainda está aberto. O pagamento à vista cobrou juros indevidos.")
        print("    AÇÃO NECESSÁRIA: Modifique o método 'calcular_valor_final' para isentar juros quando tipo_pagamento for igual a vista.")
    else:
        print("\n[OK] SUCESSO: O sistema está operando nominalmente. Ticket #102 resolvido.")

if __name__ == "__main__":
    executar_testes()