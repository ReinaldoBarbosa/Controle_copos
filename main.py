from src.consumo import registrar_consumo
from src.estoque import atualizar_estoque, salvar_estoque, add_estoque, ler_estoque
from src.relatorio import gerar_relatorio,sugerir_compra,gerar_dados_relatorio_completo
from src.email_service import enviar_email_outlook



def menu():
    while True:
        print("\n" + "="*40)
        print("🥤 SISTEMA DE CONTROLE DE COPOS")
        print("="*40)
        print("1 - Registrar consumo")
        print("2 - Adicionar estoque")
        print("3 - Ver estoque")
        print("4 - Gerar Relatório")
        print("5 - Sugestão de compra")
        print("6 - Enviar Relatorio")
        print("0 - Sair")

        opcao = input("\nEscolha: ").strip()

        # 🔹 REGISTRAR CONSUMO
        if opcao == '1':

            modo = input("⚠️ Está sem copo 110? (s/n): ").lower()

            print("\n📥 Cole os dados (ENTER vazio para finalizar):")

            linhas = []
            while True:
                linha = input()
                if linha.strip() == "":
                    break
                linhas.append(linha)

            dados = registrar_consumo(linhas, modo)

            if dados:
                estoque_atualizado = atualizar_estoque(dados)
                salvar_estoque(estoque_atualizado)
                print("✅ Consumo registrado e estoque atualizado!")
            else:
                print("⚠️ Nenhum dado válido informado.")

        # 🔹 ADICIONAR ESTOQUE
        elif opcao == '2':
            try:
                qtd_210 = int(input("Quantidade 210ml: "))
                qtd_110 = int(input("Quantidade 110ml: "))

                add_estoque(qtd_210, qtd_110)
                print("✅ Estoque atualizado!")

            except ValueError:
                print("❌ Digite apenas números!")

        # 🔹 VER ESTOQUE
        elif opcao == '3':
            estoque = ler_estoque()

            print("\n📦 ESTOQUE ATUAL:")
            print(f"Copos 210ml: {estoque.get('210', 0)}")
            print(f"Copos 110ml: {estoque.get('110', 0)}")

        # 🔹 RELATÓRIO
        elif opcao == '4':
            gerar_relatorio()

        elif opcao == '5':
            sugerir_compra()
        elif opcao == '6':
            dados = gerar_dados_relatorio_completo()  
            enviar_email_outlook(dados, "reinaldobarbosa034@gmail.com")
        # 🔹 SAIR
        elif opcao == '0':
            print("\n👋 Encerrando sistema...")
            break

        else:
            print("❌ Opção inválida!")


if __name__ == "__main__":
    menu()