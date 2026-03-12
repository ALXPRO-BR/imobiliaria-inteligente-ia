# ==================================================
# ALX Pro - Inteligência de Mercado Imobiliário
# ==================================================

def calcular_valor_sugerido(metros, quartos, valor_regiao):
    """
    Calcula um valor sugerido para o imóvel com base
    na metragem, número de quartos e valor médio da região.
    """

    base = metros * valor_regiao
    bonus_quartos = quartos * 15000
    valor_total = base + bonus_quartos

    return valor_total


def gerar_anuncio_ia(tipo_imovel, bairro, diferenciais):
    """
    Gera um exemplo de anúncio imobiliário usando
    um modelo simples de geração de texto.
    """

    print("\n=====================================")
    print("GERADOR DE ANÚNCIO - ALX PRO")
    print("=====================================")

    print(f"🏡 Tipo de imóvel: {tipo_imovel}")
    print(f"📍 Localização: {bairro}")

    print("\nDescrição sugerida:")
    print(f"Oportunidade única! {tipo_imovel} com {diferenciais}.")
    print("Localização privilegiada e excelente valorização.")
    print("Agende sua visita com a ALX Pro Tech.")


# ==================================================
# Simulação de uso do sistema
# ==================================================

metros = 120
quartos = 3
valor_regiao = 5500

valor = calcular_valor_sugerido(metros, quartos, valor_regiao)

print("=====================================")
print("AVALIAÇÃO DE IMÓVEL - ALX PRO")
print("=====================================")

print(f"Valor sugerido para avaliação: R$ {valor:,.2f}")

gerar_anuncio_ia(
    "Apartamento de Luxo",
    "Setor Oeste",
    "varanda gourmet, automação residencial e vista panorâmica"
)
