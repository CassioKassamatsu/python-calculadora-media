from main import calcular_media, verificar_aprovacao

def realizar_testes():
    print("=== INICIANDO VALIDAÇÃO DO SISTEMA ===\n")

    # Teste de média com valores normais
    print("Cenário 1: Calculando média de notas padrão [8.0, 9.0, 4.5]")
    res_media = calcular_media([8.0, 9.0, 4.5])
    print(f"Resultado: {res_media:.2f}")
    if round(res_media, 2) == 7.17:
        print("Status: OK (Cálculo correto)")
    print("-" * 30)

    # Teste de lógica de Aprovação
    print("Cenário 2: Verificando aprovação para média 7.17")
    status = verificar_aprovacao(7.17)
    print(f"Resultado: {status}")
    if status == "Aprovado":
        print("Status: OK (Critério de aprovação correto)")
    print("-" * 30)

    # Teste de média mínima zero
    print("Cenário 3: Testando estabilidade com média mínima configurada em 0.0")
    status_zero = verificar_aprovacao(5.0, media_minima=0.0)
    print(f"Resultado: {status_zero}")
    if status_zero == "Aprovado":
        print("Status: OK (Configuração de parâmetro validada)")
    print("-" * 30)

    # Teste de identificação de Limitação
    print("Cenário 4: Teste de segurança com lista vazia []")
    try:
        resultado_vazio = calcular_media([])
        print(f"Resultado: {resultado_vazio}")
    except ZeroDivisionError:
        print("Status: Erro")

    print("\n=== VALIDAÇÃO CONCLUÍDA ===")

if __name__ == "__main__":
    realizar_testes()