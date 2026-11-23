#Criar classe Anúncio
#Criar classe Plataforma
#Usa dados da tabela? Método. Se não, função.

import csv
import math
import time

class Plataforma:

    #Construtor
    def __init__(self):
        self.anuncios = []
        self.anuncios_lidos = 0
        self.anuncios_validos = 0
        self.anuncios_invalidos = 0
        self.anuncios_ausentes = 0
        self.media_preco = 0
        self.media_area = 0
        self.media_comodos = 0
        self.media_preco_m2 = 0
        self.maior_preco = None
        self.menor_preco = None
        self.maior_area = None
        self.menor_area = None
        self.maior_comodos = None
        self.menor_comodos = None
        self.maior_m2 = None
        self.menor_m2 = None
        self.ausente_preco = 0
        self.ausente_codigo_postal = 0
        self.ausente_area = 0
        self.ausente_comodos = 0
        self.ausente_lon = 0
        self.ausente_lat = 0

    def adicionar_anuncio(self, endereco, codigo_postal, preco, area, comodos, lon, lat):
        anuncio = Anuncio(endereco, codigo_postal, preco, area, comodos, lon, lat)
        anuncio.transformar_dados()
        anuncio.m2 = anuncio.criar_m2()
        self.anuncios.append(anuncio)

    def processar_base(self):

        # Iterar sobre cada linha do conteúdo do CSV
        for anuncio in self.anuncios:
            self.anuncios_lidos += 1

            if not anuncio.preco:
                self.ausente_preco += 1
            if not anuncio.codigo_postal:
                self.ausente_codigo_postal += 1
            if not anuncio.area:
                self.ausente_area += 1
            if not anuncio.comodos:
                self.ausente_comodos += 1
            if not anuncio.lon:
                self.ausente_lon += 1
            if not anuncio.lat:
                self.ausente_lat += 1

            if anuncio.preco and anuncio.codigo_postal and anuncio.comodos and anuncio.lon and anuncio.lat:
                self.anuncios_validos += 1

                if not anuncio.preco or not anuncio.area or not anuncio.comodos or not anuncio.lon or not anuncio.lat:
                    self.anuncios_ausentes += 1
            else:
                self.anuncios_invalidos += 1
                
    def calcular_medias(self):

        #Calcular totais
        total_preco = 0
        total_area = 0
        total_comodos = 0
        total_m2 = 0

        for anuncio in self.anuncios:
            if anuncio.preco:
                total_preco += anuncio.preco
            if anuncio.area:
                total_area += anuncio.area
            if anuncio.comodos:
                total_comodos += anuncio.comodos
            if anuncio.m2:
                total_m2 += anuncio.m2

        #Calcular médias
        if self.anuncios_validos > 0:
            self.media_preco = total_preco / self.anuncios_validos
            self.media_area = total_area / self.anuncios_validos
            self.media_comodos = total_comodos / self.anuncios_validos
            self.media_preco_m2 = total_m2 / self.anuncios_validos

    def maior_menor(self):

        for anuncio in self.anuncios:

            #Calcular maiores
            if anuncio.preco and anuncio.preco > self.maior_preco:
                self.maior_preco = anuncio.preco
            if anuncio.area and anuncio.area > self.maior_area:
                self.maior_area = anuncio.area
            if anuncio.comodos and anuncio.comodos > self.maior_comodos:
                self.maior_comodos = anuncio.comodos
            if anuncio.m2 and anuncio.m2 > self.maior_m2:
                self.maior_m2 = anuncio.m2

            #Calcular menores
            if anuncio.preco and (self.menor_preco is None or anuncio.preco < self.menor_preco):
                self.menor_preco = anuncio.preco
            if anuncio.area and (self.menor_area is None or anuncio.area < self.menor_area):
                self.menor_area = anuncio.area
            if anuncio.comodos and (self.menor_comodos is None or anuncio.comodos < self.menor_comodos):
                self.menor_comodos = anuncio.comodos
            if anuncio.m2 and (self.menor_m2 is None or anuncio.m2 < self.menor_m2):
                self.menor_m2 = anuncio.m2

    def ordenar(self, criterio_1, ordem_1, criterio_2, ordem_2, criterio_3, ordem_3):

        ordenada = []
        if ordem_1 == "asc":
            if ordem_2 == "asc":
                if ordem_3 == "asc":
                    ordenada = sorted(self.anuncios, key=lambda x: (x[criterio_1] is None, x[criterio_1], x[criterio_2] is None, x[criterio_2], x[criterio_3] is None, x[criterio_3]))
                else:
                    ordenada = sorted(self.anuncios, key=lambda x: (x[criterio_1] is None, x[criterio_1], x[criterio_2] is None, x[criterio_2], x[criterio_3] is None, -x[criterio_3]))
            else:
                if ordem_3 == "asc":
                    ordenada = sorted(self.anuncios, key=lambda x: (x[criterio_1] is None, x[criterio_1], x[criterio_2] is None, -x[criterio_2], x[criterio_3] is None, x[criterio_3]))
                else:
                    ordenada = sorted(self.anuncios, key=lambda x: (x[criterio_1] is None, x[criterio_1], x[criterio_2] is None, -x[criterio_2], x[criterio_3] is None, -x[criterio_3]))
        else:
            if ordem_2 == "asc":
                ordenada = sorted(self.anuncios,  key=lambda x: (x[criterio_1] is None, -x[criterio_1], x[criterio_2] is None, x[criterio_2], x[criterio_3] is None, x[criterio_3]))
            else:
                ordenada = sorted(self.anuncios, key=lambda x: (x[criterio_1] is None, -x[criterio_1], x[criterio_2] is None, -x[criterio_2], x[criterio_3] is None, -x[criterio_3]))

        for anuncio in ordenada:
            plataforma_ordenada = Plataforma()
            plataforma_ordenada.anuncios.append(anuncio.endereco, anuncio.codigo_postal, anuncio.preco, anuncio.area, anuncio.comodos, anuncio.lon, anuncio.lat)
        
        return plataforma_ordenada
    
    def quantificar(self):

        # Quantidade de anúncios por número de cômodos
        qua_comodos = {}
        qua_cp = {}

        for anuncio in self.anuncios:
            if anuncio.comodos:
                if anuncio.comodos not in qua_comodos:
                    qua_comodos[anuncio.comodos] = {"total": 1, "valor": anuncio.preco, "area": anuncio.area}
                else:
                    qua_comodos[anuncio.comodos]["total"] += 1
                    qua_comodos[anuncio.comodos]["valor"] += anuncio.preco
                    qua_comodos[anuncio.comodos]["area"] += anuncio.area
            if anuncio.codigo_postal:
                if anuncio.codigo_postal not in qua_cp:
                    qua_cp[anuncio.codigo_postal] = {"total": 1, "valor": anuncio.preco, "area": anuncio.area}
                else:
                    qua_cp[anuncio.codigo_postal]["total"] += 1
                    qua_cp[anuncio.codigo_postal]["valor"] += anuncio.preco
                    qua_cp[anuncio.codigo_postal]["area"] += anuncio.area

        for anuncio in qua_comodos:
            qua_comodos[anuncio]["preco_medio"] = qua_comodos[anuncio]["valor"] / qua_comodos[anuncio]["total"]
            qua_comodos[anuncio]["area_media"] = qua_comodos[anuncio]["area"] / qua_comodos[anuncio]["total"]

        for anuncio in qua_cp:
            qua_cp[anuncio]["preco_medio"] = qua_cp[anuncio]["valor"] / qua_cp[anuncio]["total"]
            qua_cp[anuncio]["area_media"] = qua_cp[anuncio]["area"] / qua_cp[anuncio]["total"]
        
        self.qua_comodos = qua_comodos
        self.qua_cp = qua_cp

    def classificacao(self, pesos=(0.60, 0.25, 0.15), corte=0.5, limite=3.0):

        #Classificação de anúncios criada pelo usuário
        validos = [a for a in self.anuncios if a.m2 is not None and a.preco is not None and a.comodos is not None]

        def media_desvio(valores):
            media = sum(valores) / len(valores)
            desvio = math.sqrt(sum((x - media) ** 2 for x in valores) / len(valores))
            return media, desvio

        m_m2, dp_m2 = media_desvio([a.m2 for a in validos])
        m_preco, dp_preco = media_desvio([a.preco for a in validos])
        m_comodos, dp_comodos = media_desvio([a.comodos for a in validos])

        def pontos(x, m, dp):
            return max(-limite, min(limite, (x - m) / dp))

        p_m2, p_preco, p_comodos = pesos

        for anuncio in self.anuncios:
            if anuncio not in validos:
                anuncio.score, anuncio.classificacao = None, "Dados insuficientes"
                continue

            anuncio.score = (p_m2 * pontos(anuncio.m2, m_m2, dp_m2) +
                            p_preco * pontos(anuncio.preco, m_preco, dp_preco) +
                            p_comodos * pontos(anuncio.comodos, m_comodos, dp_comodos))
            
            if anuncio.score <= -corte:
                anuncio.classificacao = "Menor custo relativo"
            elif anuncio.score >= corte:
                anuncio.classificacao = "Maior custo relativo"
            else:
                anuncio.classificacao = "Custo relativo intermediário"

    def filtrar_cp(self):

        #Sentinela
        sent = True

        #Filtrar os dados por zip
        while sent:

            filtro = input("Digite o código postal que deseja filtrar: ")

            if filtro:
                sent = False

        plataforma_fcp = Plataforma()

        for anuncio in self.anuncios:
            if anuncio.codigo_postal:
                if anuncio.codigo_postal == filtro:
                    plataforma_fcp.adicionar_anuncio(anuncio.endereco, anuncio.codigo_postal, anuncio.preco, anuncio.area, anuncio.comodos, anuncio.lon, anuncio.lat)

        return plataforma_fcp          
                    
    def filtrar_preco(self):

        #Sentinela
        sent = True

        #Filtrar dados por price
        while sent:
            try:
                max_preco = int(input("Digite o preço máximo que deseja filtrar: "))
                min_preco = int(input("Digite o preço mínimo que deseja filtrar: "))
            except ValueError:
                print("Por favor, digite valores numéricos válidos.")
            else:
                if max_preco >= min_preco:
                    sent = False

        plataforma_fpreco = Plataforma()

        for anuncio in self.anuncios:
            if anuncio.preco:
                if min_preco <= anuncio.preco <= max_preco:
                    plataforma_fpreco.adicionar_anuncio(anuncio.endereco, anuncio.codigo_postal, anuncio.preco, anuncio.area, anuncio.comodos, anuncio.lon, anuncio.lat)

        return plataforma_fpreco

    def filtrar_area(self):

        #Sentinela
        sent = True

        #Filtrar dados por area
        while sent:

            try:
                max_area = int(input("Digite a área máxima que deseja filtrar: "))
                min_area = int(input("Digite a área mínima que deseja filtrar: "))
            except ValueError:
                print("Por favor, digite valores numéricos válidos.")
            else:
                if max_area >= min_area:
                    sent = False

        plataforma_farea = Plataforma()

        for anuncio in self.anuncios:
            if anuncio.area:
                if min_area <= anuncio.area <= max_area:
                    plataforma_farea.adicionar_anuncio(anuncio.endereco, anuncio.codigo_postal, anuncio.preco, anuncio.area, anuncio.comodos, anuncio.lon, anuncio.lat)

        return plataforma_farea

    def filtrar_comodos(self):

        #Sentinela
        sent = True

        #Filtrar dados por room
        while sent:

            try:
                max_comodos = int(input("Digite o número máximo de cômodos que deseja filtrar: "))
                min_comodos = int(input("Digite o número mínimo de cômodos que deseja filtrar: "))
            except ValueError:
                print("Por favor, digite valores numéricos válidos.")
            else:
                if max_comodos >= min_comodos:
                    sent = False

        plataforma_fcomodos = Plataforma()

        for anuncio in self.anuncios:
            if anuncio.comodos:
                if min_comodos <= anuncio.comodos <= max_comodos:
                    plataforma_fcomodos.adicionar_anuncio(anuncio.endereco, anuncio.codigo_postal, anuncio.preco, anuncio.area, anuncio.comodos, anuncio.lon, anuncio.lat)

        return plataforma_fcomodos

    def filtrar_long(self):

        #Sentinela
        sent = True

        #Filtrar dados por longitude
        while sent:

            try:
                max_long = float(input("Digite a longitude máxima que deseja filtrar: "))
                min_long = float(input("Digite a longitude mínima que deseja filtrar: "))
            except ValueError:
                print("Por favor, digite valores numéricos válidos.")
            else:
                if max_long >= min_long:
                    sent = False

        plataforma_flong = Plataforma()

        for anuncio in self.anuncios:
            if anuncio.lon:
                if min_long <= anuncio.lon <= max_long:
                    plataforma_flong.adicionar_anuncio(anuncio.endereco, anuncio.codigo_postal, anuncio.preco, anuncio.area, anuncio.comodos, anuncio.lon, anuncio.lat)

        return plataforma_flong

    def filtrar_lat(self):

        #Sentinela
        sent = True
    
        #Filtrar dados por latitude
        while sent:
        
            try:
                max_lat = float(input("Digite a latitude máxima (Lat) que deseja filtrar: "))
                min_lat = float(input("Digite a latitude mínima (Lat) que deseja filtrar: "))
            except ValueError:
                print("Por favor, digite valores numéricos válidos.")
            else:
                if max_lat >= min_lat:
                    sent = False
    
        plataforma_flat = Plataforma()
    
        for anuncio in self.anuncios:
            if anuncio.lat:
                if min_lat <= anuncio.lat <= max_lat:
                    plataforma_flat.adicionar_anuncio(anuncio.endereco, anuncio.codigo_postal, anuncio.preco, anuncio.area, anuncio.comodos, anuncio.lon, anuncio.lat)

        return plataforma_flat

    def exibir(self):

        #Exibir anúncios
        sent = True
        while sent:
            try:
                quantidade = int(input("Digite a quantidade de anúncios que deseja exibir: "))
                sent = False
            except ValueError:
                print("Por favor, digite um valor numérico válido.")
        
        for anuncio in self.anuncios[:quantidade]:
            print(f"Endereço: {anuncio.endereco}, Código Postal: {anuncio.codigo_postal}, Preço: {anuncio.preco}, Área: {anuncio.area}, Cômodos: {anuncio.comodos}, Longitude: {anuncio.lon}, Latitude: {anuncio.lat}, Preço/m²: {anuncio.m2}")

    def relatorio(self):

        #Gerar dados
        self.processar_base()
        self.calcular_medias()
        self.maior_menor()
        
        #Gerar relatório
        with open("relatorio.txt", "w") as arquivo:
            arquivo.write(f"Anúncios lidos: {self.anuncios_lidos}\n")
            arquivo.write(f"Anúncios válidos: {self.anuncios_validos}\n")
            arquivo.write(f"Anúncios inválidos: {self.anuncios_invalidos}\n")
            arquivo.write(f"Anúncios ausentes: {self.anuncios_ausentes}\n")
            arquivo.write(f"Média de preço: {self.media_preco}\n")
            arquivo.write(f"Média de área: {self.media_area}\n")
            arquivo.write(f"Média de cômodos: {self.media_comodos}\n")
            arquivo.write(f"Média de preço/m²: {self.media_preco_m2}\n")
            arquivo.write(f"Maior preço: {self.maior_preco}\n")
            arquivo.write(f"Menor preço: {self.menor_preco}\n")
            arquivo.write(f"Maior área: {self.maior_area}\n")
            arquivo.write(f"Menor área: {self.menor_area}\n")
            arquivo.write(f"Maior número de cômodos: {self.maior_comodos}\n")
            arquivo.write(f"Menor número de cômodos: {self.menor_comodos}\n")
            arquivo.write(f"Maior preço/m²: {self.maior_m2}\n")
            arquivo.write(f"Menor preço/m²: {self.menor_m2}\n")
        arquivo.close()
    
class Anuncio:
        
    #Construtor
    def __init__(self, endereco, codigo_postal, preco, area, comodos, lon, lat):
        self.endereco = endereco
        self.codigo_postal = codigo_postal
        self.preco = preco
        self.area = area
        self.comodos = comodos
        self.lon = lon
        self.lat = lat
        self.m2 = None
    
    def transformar_dados(self):

        #Transformar tipos de dados para manipulação
        if self.preco:
            if self.preco != "NA":
                self.preco = float(self.preco)
            else:
                self.preco = None
        if self.area:
            if self.area != "NA":
                self.area = float(self.area)
            else:
                self.area = None
        if self.comodos:
            if self.comodos != "NA":
                self.comodos = int(self.comodos)
            else:
                self.comodos = None
        if self.lon:
            if self.lon != "NA":
                self.lon = float(self.lon)
            else:
                self.lon = None
        if self.lat:
            if self.lat != "NA":
                self.lat = float(self.lat)
            else:
                self.lat = None

    def  criar_m2(self):
        if self.area and self.preco:
            self.m2 = self.preco / self.area
        else:
            self.m2 = None

def carregar_dados():
    plataforma1 = Plataforma()
    try:
        with open("HousingPrices-Amsterdam-August-2021 (2).csv", "r",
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

    menu(tabela)

def menu(tabela):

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
        print("0. Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            tabela.processar_base()
            print("Base de dados processada com sucesso!")
            print(f"Anúncios lidos: {tabela.anuncios_lidos}")
            print(f"Anúncios válidos: {tabela.anuncios_validos}")
            print(f"Anúncios inválidos: {tabela.anuncios_invalidos}")
            print(f"Anúncios ausentes: {tabela.anuncios_ausentes}")
        elif opcao == "2":
            tabela.calcular_medias()
            print("Médias calculadas com sucesso!")
            print(f"Média de preço: {tabela.media_preco}")
            print(f"Média de área: {tabela.media_area}")
            print(f"Média de cômodos: {tabela.media_comodos}")
            print(f"Média de preço/m²: {tabela.media_preco_m2}")
        elif opcao == "3":
            tabela.maior_menor()
            print("Maior e menor calculados com sucesso!")
            print(f"Maior preço: {tabela.maior_preco}")
            print(f"Menor preço: {tabela.menor_preco}")
            print(f"Maior área: {tabela.maior_area}")
            print(f"Menor área: {tabela.menor_area}")
            print(f"Maior número de cômodos: {tabela.maior_comodos}")
            print(f"Menor número de cômodos: {tabela.menor_comodos}")
            print(f"Maior preço/m²: {tabela.maior_m2}")
            print(f"Menor preço/m²: {tabela.menor_m2}")
        elif opcao == "4":
            criterio_1 = input("Digite o primeiro critério (preco, area, comodos, m2): ")
            ordem_1 = input("Digite a ordem para o primeiro critério (asc ou desc): ")
            criterio_2 = input("Digite o segundo critério (preco, area, comodos, m2): ")
            ordem_2 = input("Digite a ordem para o segundo critério (asc ou desc): ")
            criterio_3 = input("Digite o terceiro critério (preco, area, comodos, m2): ")
            ordem_3 = input("Digite a ordem para o terceiro critério (asc ou desc): ")
            tabela_ordenada = tabela.ordenar(criterio_1, ordem_1, criterio_2, ordem_2, criterio_3, ordem_3)
            print("Anúncios ordenados com sucesso!")
            menu(tabela_ordenada)
        elif opcao == "5":
            tabela.quantificar()
            print("Anúncios quantificados com sucesso!")
            print("Quantidade de anúncios por número de cômodos:")
            for comodos, dados in tabela.qua_comodos.items():
                print(f"{comodos} cômodos: {dados['total']} anúncios, preço médio: {dados['preco_medio']}, área média: {dados['area_media']}")
            print("Quantidade de anúncios por código postal:")
            for cp, dados in tabela.qua_cp.items():
                print(f"Código postal {cp}: {dados['total']} anúncios, preço médio: {dados['preco_medio']}, área média: {dados['area_media']}")
        elif opcao == "6":
            pesos = input("Digite os pesos para m2, preco e comodos (separados por vírgula): ")
            corte = float(input("Digite o valor de corte: "))
            limite = float(input("Digite o valor de limite: "))
            pesos = tuple(map(float, pesos.split(",")))
            tabela.classificacao(pesos, corte, limite)
            print("Classificação de anúncios realizada com sucesso!")
        elif opcao == "7":
            tabela_filtrada = tabela.filtrar_cp()
            print("Filtragem por código postal realizada com sucesso!")
            menu(tabela_filtrada)
        elif opcao == "8":
            tabela_filtrada = tabela.filtrar_preco()
            print("Filtragem por preço realizada com sucesso!")
            menu(tabela_filtrada)
        elif opcao == "9":
            tabela_filtrada = tabela.filtrar_area()
            print("Filtragem por área realizada com sucesso!")
            menu(tabela_filtrada)
        elif opcao == "10":
            tabela_filtrada = tabela.filtrar_comodos()
            print("Filtragem por número de cômodos realizada com sucesso!")
            menu(tabela_filtrada)
        elif opcao == "11":
            tabela_filtrada = tabela.filtrar_long()
            print("Filtragem por longitude realizada com sucesso!")
            menu(tabela_filtrada)
        elif opcao == "12":
            tabela_filtrada = tabela.filtrar_lat()
            print("Filtragem por latitude realizada com sucesso!")
            menu(tabela_filtrada)
        elif opcao == "13":
            tabela.exibir()
        elif opcao == "14":
            tabela.relatorio()
        elif opcao == "0":
            sent = False
            print("Saindo do programa...")
        else:
            print("Opção inválida. Tente novamente.")


if __name__ == "__main__":
    main()