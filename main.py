import csv
import time
from plataforma import Plataforma


def carregar_dados():
    
    #Carregar dados do arquivo CSV e criar uma instância da classe Plataforma
    plataforma1 = Plataforma()
    try:
        with open("HousingPrices-Amsterdam-August-2021.csv", "r",
                  newline="", encoding="utf-8") as arquivo:
            for linha in csv.DictReader(arquivo):
                plataforma1.adicionar_anuncio(
                    linha["Address"],
                    linha["Zip"],
                    linha["Price"],
                    linha["Area"],
                    linha["Room"],
                    linha["Lon"],
                    linha["Lat"],
                )
    except FileNotFoundError:
        print("Arquivo não encontrado.")
        return None
    return plataforma1

def main():

    # Inicializar programa e ler dados
    print("Iniciando programa")
    for i in range(5):
        print(".", end="", flush=True)
        time.sleep(0.5)
    print("\nPrograma inicializado com sucesso!")
    print("\nCarregando dados")
    for i in range(5):
        print(".", end="", flush=True)
        time.sleep(0.5)
    print("\nDados carregados com sucesso!")

    tabela = carregar_dados()

    if tabela is None:
        return

    menu(tabela)

def menu(tabela, nivel=0):

    #Menu de opções para o usuário
    sent = True
    while sent:
        print("\nMenu de opções:")
        print("1. Processar base de dados")
        print("2. Calcular médias")
        print("3. Calcular maior e menor")
        print("4. Ordenar anúncios")
        print("5. Quantificar anúncios")
        print("6. Classificação de anúncios")
        print("7. Filtrar por código postal")
        print("8. Filtrar por preço")
        print("9. Filtrar por área")
        print("10. Filtrar por número de cômodos")
        print("11. Filtrar por longitude")
        print("12. Filtrar por latitude")
        print("13. Exibir anúncios")
        print("14. Gerar relatório")
        if nivel == 0:                #Gerenciamento de níveis do menu, para voltar ao menu anterior ou sair do programa
            print("0. Sair do programa")
        else:
            print("0. Voltar ao menu anterior")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":

            #Processar base de dados
            tabela.processar_base()
            print("Base de dados processada com sucesso!")
            print(f"Anúncios lidos: {tabela.anuncios_lidos}")
            print(f"Anúncios válidos: {tabela.anuncios_validos}")
            print(f"Anúncios inválidos: {tabela.anuncios_invalidos}")
            print(f"Anúncios ausentes: {tabela.anuncios_ausentes}")
        
        elif opcao == "2":

            #Calcular médias
            tabela.calcular_medias()
            print("Médias calculadas com sucesso!")
            print(f"Média de preço: {tabela.media_preco:.2f}")
            print(f"Média de área: {tabela.media_area:.2f}")
            print(f"Média de cômodos: {tabela.media_comodos:.2f}")
            print(f"Média de preço/m²: {tabela.media_preco_m2:.2f}")
        
        elif opcao == "3":

            #Calcular maior e menor
            if not tabela.anuncios:
                print("Não há anúncios para calcular maior e menor.")
                continue
            tabela.maior_menor()
            print("Maior e menor calculados com sucesso!")
            print(f"Maior preço: {tabela.maior_preco:.2f}")
            print(f"Menor preço: {tabela.menor_preco:.2f}")
            print(f"Maior área: {tabela.maior_area:.2f}")
            print(f"Menor área: {tabela.menor_area:.2f}")
            print(f"Maior número de cômodos: {tabela.maior_comodos:.2f}")
            print(f"Menor número de cômodos: {tabela.menor_comodos:.2f}")
            print(f"Maior preço/m²: {tabela.maior_m2:.2f}")
            print(f"Menor preço/m²: {tabela.menor_m2:.2f}")
        
        elif opcao == "4":

            #Ordenar anúncios
            criterio_1 = input("Digite o primeiro critério (preco, area, comodos, m2): ")
            ordem_1 = input("Digite a ordem para o primeiro critério (asc ou desc): ")
            criterio_2 = input("Digite o segundo critério (preco, area, comodos, m2): ")
            ordem_2 = input("Digite a ordem para o segundo critério (asc ou desc): ")
            criterio_3 = input("Digite o terceiro critério (preco, area, comodos, m2): ")
            ordem_3 = input("Digite a ordem para o terceiro critério (asc ou desc): ")
            tabela_ordenada = tabela.ordenar(criterio_1, ordem_1, criterio_2, ordem_2, criterio_3, ordem_3)
            print("Anúncios ordenados com sucesso!")
            menu(tabela_ordenada, nivel + 1)
        
        elif opcao == "5":

            #Quantificar anúncios
            tabela.quantificar()
            print("Anúncios quantificados com sucesso!")
            print("Quantidade de anúncios por número de cômodos:")
            for comodos, dados in tabela.qua_comodos.items():
                print(f"{comodos} cômodos: {dados['total']} anúncios, preço médio: {dados['preco_medio']}, área média: {dados['area_media']}")
            print("Quantidade de anúncios por código postal:")
            for cp, dados in tabela.qua_cp.items():
                print(f"Código postal {cp}: {dados['total']} anúncios, preço médio: {dados['preco_medio']}, área média: {dados['area_media']}")
        
        elif opcao == "6":

            #Classificação de anúncios
            if tabela.classificacao():
                print("Classificação de anúncios realizada com sucesso!")
            else:
                print("Não há anúncios válidos para classificação.")

        elif opcao == "7":
            
            #Filtrar por código postal
            tabela_filtrada = tabela.filtrar_cp()
            print("Filtragem por código postal realizada com sucesso!")
            menu(tabela_filtrada, nivel + 1)
        elif opcao == "8":

            #Filtrar por preço
            tabela_filtrada = tabela.filtrar_preco()
            print("Filtragem por preço realizada com sucesso!")
            menu(tabela_filtrada, nivel + 1)

        elif opcao == "9":

            #Filtrar por área
            tabela_filtrada = tabela.filtrar_area()
            print("Filtragem por área realizada com sucesso!")
            menu(tabela_filtrada, nivel + 1)

        elif opcao == "10":

            #Filtrar por número de cômodos
            tabela_filtrada = tabela.filtrar_comodos()
            print("Filtragem por número de cômodos realizada com sucesso!")
            menu(tabela_filtrada, nivel + 1)

        elif opcao == "11":

            #Filtrar por longitude
            tabela_filtrada = tabela.filtrar_long()
            print("Filtragem por longitude realizada com sucesso!")
            menu(tabela_filtrada, nivel + 1)

        elif opcao == "12":

            #Filtrar por latitude
            tabela_filtrada = tabela.filtrar_lat()
            print("Filtragem por latitude realizada com sucesso!")
            menu(tabela_filtrada, nivel + 1)

        elif opcao == "13":

            #Exibir anúncios
            tabela.exibir()

        elif opcao == "14":

            #Gerar relatório
            tabela.relatorio()
            print("Relatório gerado com sucesso!")

        elif opcao == "0":

            #Sair do programa ou voltar ao menu anterior
            sent = False
            if nivel == 0:
                print("Saindo do programa...")
            else:
                print("Voltando para a base anterior...")
        else:
            print("Opção inválida. Tente novamente.")


if __name__ == "__main__":
    main()