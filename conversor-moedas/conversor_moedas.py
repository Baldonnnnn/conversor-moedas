# Conversor de Moedas
# Autor: Miguel Baldon
# GitHub: github.com/Baldonnnnn

def converter_moeda(valor, de_moeda, para_moeda):
    taxas = {
        "BRL": 1.0,
        "USD": 0.20,
        "EUR": 0.18,
        "GBP": 0.16,
        "JPY": 29.50,
        "ARS": 190.0,
        "BTC": 0.0000033
    }

    if de_moeda not in taxas or para_moeda not in taxas:
        return None

    em_brl = valor / taxas[de_moeda]
    resultado = em_brl * taxas[para_moeda]
    return round(resultado, 4)


def exibir_menu():
    moedas = ["BRL", "USD", "EUR", "GBP", "JPY", "ARS", "BTC"]
    print("\n" + "=" * 40)
    print("       CONVERSOR DE MOEDAS")
    print("=" * 40)
    print("Moedas disponíveis:")
    for i, moeda in enumerate(moedas, 1):
        print(f"  {i}. {moeda}")
    print("=" * 40)


def main():
    while True:
        exibir_menu()
        try:
            valor = float(input("\nDigite o valor: "))
            de_moeda = input("De qual moeda (ex: BRL): ").upper()
            para_moeda = input("Para qual moeda (ex: USD): ").upper()

            resultado = converter_moeda(valor, de_moeda, para_moeda)

            if resultado is None:
                print("\n❌ Moeda inválida! Verifique as opções.")
            else:
                print(f"\n✅ {valor} {de_moeda} = {resultado} {para_moeda}")

        except ValueError:
            print("\n❌ Valor inválido! Digite um número.")

        continuar = input("\nConverter novamente? (s/n): ").lower()
        if continuar != "s":
            print("\nObrigado por usar o Conversor de Moedas!")
            break


if __name__ == "__main__":
    main()
