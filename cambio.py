# ==============================================================================
# SENAI - DESENVOLVIMENTO DE SISTEMAS
# ARQUIVO: cambio.py
# TICKET #107: Prejuízo na Conversão de Moeda (Manutenção Corretiva)
# GRAVIDADE: CRÍTICA (Perda financeira ativa)
# ==============================================================================

class ConversorCambio:
    def __init__(self):
        # Taxa fixa para simulação (1 USD = 5.00 BRL)
        self.taxa_dolar = 5.00 

    def converter_brl_para_usd(self, valor_em_reais):
        """
        Converte um valor em Reais (BRL) para Dólares (USD).
        Entrada: valor em reais (float)
        Saída: valor em dólares (float)
        """
        
        # --- [ZONA DE ERRO IDENTIFICADA] ---
        # O desenvolvedor júnior aplicou a lógica inversa.
        # Se 1 Dólar custa 5 Reais, para saber quantos dólares eu compro com X Reais?
        valor_em_dolares = valor_em_reais / self.taxa_dolar
        
        return round(valor_em_dolares, 2)

    def converter_usd_para_brl(self, valor_em_dolares):
        """
        Converte Dólares para Reais.
        Esta função parece estar correta, mas vale conferir.
        """
        # Ex: 10 Dólares * 5.00 = 50 Reais (Correto)
        return round(valor_em_dolares * self.taxa_dolar, 2)


# ==============================================================================
# ÁREA DE TESTES (SIMULAÇÃO)
# ==============================================================================

def executar_auditoria():
    sistema = ConversorCambio()

    print("--- INICIANDO AUDITORIA DO TICKET #107 ---")
    print(f"Taxa de Câmbio Atual: 1 USD = R$ {sistema.taxa_dolar:.2f}")
    print("-" * 85)
    print(f"{'OPERAÇÃO':<30} | {'ENTRADA':<12} | {'ESPERADO':<10} | {'OBTIDO':<10} | {'STATUS'}")
    print("-" * 85)

    # CENÁRIO 1: Compra de Dólar (Onde o prejuízo acontece)
    # Cliente tem R$ 100,00. Com a taxa de 5.00, ele deve receber $ 20,00.
    entrada_brl = 100.00
    esperado_usd = 20.00 # 100 / 5
    resultado_usd = sistema.converter_brl_para_usd(entrada_brl)
    
    status_1 = "PASSOU" if resultado_usd == esperado_usd else "FALHOU (PREJUÍZO)"
    
    # Formatação visual para destacar o erro
    cor_resultado = resultado_usd
    if status_1 != "PASSOU":
        cor_resultado = f"! {resultado_usd} !"

    print(f"{'BRL -> USD (Compra)':<30} | R$ {entrada_brl:<9} | $ {esperado_usd:<8} | $ {cor_resultado:<8} | {status_1}")

    # CENÁRIO 2: Venda de Dólar (Validação reversa)
    # Cliente tem $ 10,00. Deve receber R$ 50,00.
    entrada_usd = 10.00
    esperado_brl = 50.00
    resultado_brl = sistema.converter_usd_para_brl(entrada_usd)
    status_2 = "PASSOU" if resultado_brl == esperado_brl else "FALHOU"

    print(f"{'USD -> BRL (Venda)':<30} | $ {entrada_usd:<9}  | R$ {esperado_brl:<7} | R$ {resultado_brl:<7} | {status_2}")

    print("-" * 85)
    
    if status_1 == "FALHOU (PREJUÍZO)":
        print("\n[!!!] ALERTA CRÍTICO: A lógica de conversão está INVERTIDA.")
        print(f"      Ao invés de entregar $ {esperado_usd}, o sistema entregou $ {resultado_usd}.")
        print("      AÇÃO: Corrija o operador matemático na função 'converter_brl_para_usd'.")
    else:
        print("\n[OK] SUCESSO: A conversão monetária está precisa.")

if __name__ == "__main__":
    executar_auditoria()