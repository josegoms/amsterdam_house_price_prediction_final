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
        self.zerar_estatisticas()
        self.qua_comodos = {}
        self.qua_cp = {}

    def zerar_estatisticas(self):
        self.anuncios_lidos = 0
        self.anuncios_validos = 0
        self.anuncios_invalidos = 0
        self.anuncios_ausentes = 0
        self.media_preco = 0
        self.media_area = 0
        self.media_comodos = 0
        self.media_preco_m2 = 0
        self.maior_preco = 0
        self.menor_preco = None
        self.maior_area = 0
        self.menor_area = None
        self.maior_comodos = 0
        self.menor_comodos = None
        self.maior_m2 = 0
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
        anuncio.criar_m2()
        self.anuncios.append(anuncio)

    def processar_base(self):

        self.zerar_estatisticas()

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

                if not anuncio.area:
                    self.anuncios_ausentes += 1
            else:
                self.anuncios_invalidos += 1
                
    def calcular_medias(self):

        #Calcular totais
        total_preco = 0
        total_area = 0
        total_comodos = 0
        total_m2 = 0
        n_preco = 0
        n_area = 0
        n_comodos = 0
        n_m2 = 0

        for anuncio in self.anuncios:
            if anuncio.preco:
                total_preco += anuncio.preco
                n_preco += 1
            if anuncio.area:
                total_area += anuncio.area
                n_area += 1
            if anuncio.comodos:
                total_comodos += anuncio.comodos
                n_comodos += 1
            if anuncio.m2:
                total_m2 += anuncio.m2
                n_m2 += 1

        #Calcular médias
        if n_preco > 0:
            self.media_preco = total_preco / n_preco
        if n_area > 0:
            self.media_area = total_area / n_area
        if n_comodos > 0:
            self.media_comodos = total_comodos / n_comodos
        if n_m2 > 0:
            self.media_preco_m2 = total_m2 / n_m2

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

        def chave(x):
            partes = []

            for criterio, ordem in ((criterio_1, ordem_1), (criterio_2, ordem_2), (criterio_3, ordem_3)):
                valor = getattr(x, criterio)
                if valor is None:
                    partes.append((1, 0))
                elif ordem == "asc":
                    partes.append(0, valor)
                else:
                    partes.append(0, -valor)
        
        plataforma_ordenada = Plataforma()
        plataforma_ordenada.anuncios = sorted(self.anuncios, key=chave)
        return plataforma_ordenada
    
    def quantificar(self):

        # Quantidade de anúncios por número de cômodos
        qua_comodos = {}
        qua_cp = {}

        for anuncio in self.anuncios:
            linhas = []
            if anuncio.comodos:
                linhas.append((qua_comodos, anuncio.comodos))
            if anuncio.codigo_postal:
                linhas.append((qua_cp, anuncio.codigo_postal))

            for destino, chaves in linhas:
                dest = destino.setdefault(chaves, {"total": 0, "valor": 0, "area": 0, "d_preco": 0, "d_area": 0})

                dest["total"] += 1
                if anuncio.preco:
                    dest["valor"] += anuncio.preco
                    dest["d_preco"] += 1
                if anuncio.area:
                    dest["area"] += anuncio.area
                    dest["d_area"] += 1
            
        for destino in (qua_comodos, qua_cp):
            for dados in destino.values():
                    dados["preco_medio"] = dados["valor"] / dados["d_preco"] if dados["d_preco"] else None
                    dados["area_media"] = dados["area"] / dados["d_area"] if dados["d_area"] else None
        
        self.qua_comodos = qua_comodos
        self.qua_cp = qua_cp

    def classificacao(self, pesos=(0.60, 0.25, 0.15), corte=0.5, limite=3.0):

        #Classificação de anúncios criada pelo usuário
        validos = [a for a in self.anuncios if a.m2 is not None and a.preco is not None and a.comodos is not None]

        if not validos:
            return False

        def media_desvio(valores):
            media = sum(valores) / len(valores)
            desvio = math.sqrt(sum((x - media) ** 2 for x in valores) / len(valores))
            return media, desvio

        m_m2, dp_m2 = media_desvio([a.m2 for a in validos])
        m_preco, dp_preco = media_desvio([a.preco for a in validos])
        m_comodos, dp_comodos = media_desvio([a.comodos for a in validos])

        def pontos(x, m, dp):
            if dp == 0:
                return 0.0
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

        return True

    def filtrar_cp(self):

        #Sentinela
        sent = True

        #Filtrar os dados por zip
        while sent:

            filtro = input("Digite o código postal que deseja filtrar: ").replace(" ", "").upper()

            if filtro:
                sent = False

        plataforma_fcp = Plataforma()

        for anuncio in self.anuncios:
            if anuncio.codigo_postal:
                if anuncio.codigo_postal.replace(" ", "").upper() == filtro:
                    plataforma_fcp.adicionar_anuncio(anuncio.endereco, anuncio.codigo_postal, anuncio.preco, anuncio.area, anuncio.comodos, anuncio.lon, anuncio.lat)

        return plataforma_fcp          
                    
    def filtrar_preco(self):

        #Sentinela
        sent = True

        #Filtrar dados por price
        while sent:
            try:
                max_preco = float(input("Digite o preço máximo que deseja filtrar: ").replace(",", "."))
                min_preco = float(input("Digite o preço mínimo que deseja filtrar: ").replace(",", "."))
            except ValueError:
                print("Por favor, digite valores numéricos válidos.")
            else:
                if max_preco >= min_preco:
                    sent = False
                else:
                    print("O preço máximo não pode ser menor que o mínimo. Tente novamente.")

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
                max_area = float(input("Digite a área máxima que deseja filtrar: ").replace(",", "."))
                min_area = float(input("Digite a área mínima que deseja filtrar: ").replace(",", "."))
            except ValueError:
                print("Por favor, digite valores numéricos válidos.")
            else:
                if max_area >= min_area:
                    sent = False
                else:
                    print("A área máxima não pode ser menor que a mínima. Tente novamente.")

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
                else:
                    print("O número máximo de cômodos não pode ser menor que o mínimo. Tente novamente.")
                    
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
                max_long = float(input("Digite a longitude máxima que deseja filtrar: ").replace(",", "."))
                min_long = float(input("Digite a longitude mínima que deseja filtrar: ").replace(",", "."))
            except ValueError:
                print("Por favor, digite valores numéricos válidos.")
            else:
                if max_long >= min_long:
                    sent = False
                else:
                    print("A longitude máxima não pode ser menor que a mínima. Tente novamente.")
                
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
                max_lat = float(input("Digite a latitude máxima (Lat) que deseja filtrar: ").replace(",", "."))
                min_lat = float(input("Digite a latitude mínima (Lat) que deseja filtrar: ").replace(",", "."))
            except ValueError:
                print("Por favor, digite valores numéricos válidos.")
            else:
                if max_lat >= min_lat:
                    sent = False
                else:
                    print("A latitude máxima não pode ser menor que a mínima. Tente novamente.")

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
            print(f"Endereço: {anuncio.endereco}, Código Postal: {anuncio.codigo_postal}, Preço: {anuncio.preco}, Área: {anuncio.area}, Cômodos: {anuncio.comodos}, Longitude: {anuncio.lon}, Latitude: {anuncio.lat}, Preço/m²: {anuncio.m2}, Score: {getattr(anuncio, 'score', 'N/A')}, Classificação: {getattr(anuncio, 'classificacao', 'N/A')}")

    def relatorio(self):

        #Gerar dados
        self.processar_base()
        self.calcular_medias()
        self.maior_menor()
        
        #Gerar relatório
        with open("relatorio.txt", "w", encoding="utf-8") as arquivo:
            arquivo.write(f"Anúncios lidos: {self.anuncios_lidos}\n")
            arquivo.write(f"Anúncios válidos: {self.anuncios_validos}\n")
            arquivo.write(f"Anúncios inválidos: {self.anuncios_invalidos}\n")
            arquivo.write(f"Anúncios ausentes: {self.anuncios_ausentes}\n")
            arquivo.write(f"Média de preço: {self.media_preco:.2f}\n")
            arquivo.write(f"Média de área: {self.media_area:.2f}\n")
            arquivo.write(f"Média de cômodos: {self.media_comodos:.2f}\n")
            arquivo.write(f"Média de preço/m²: {self.media_preco_m2:.2f}\n")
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
        self.score = None
        self.classificacao = None
        
    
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
        if nivel == 0:
            print("0. Sair do programa")
        else:
            print("0. Voltar ao menu anterior")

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
            print(f"Média de preço: {tabela.media_preco:.2f}")
            print(f"Média de área: {tabela.media_area:.2f}")
            print(f"Média de cômodos: {tabela.media_comodos:.2f}")
            print(f"Média de preço/m²: {tabela.media_preco_m2:.2f}")
        elif opcao == "3":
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
            tabela.quantificar()
            print("Anúncios quantificados com sucesso!")
            print("Quantidade de anúncios por número de cômodos:")
            for comodos, dados in tabela.qua_comodos.items():
                print(f"{comodos} cômodos: {dados['total']} anúncios, preço médio: {dados['preco_medio']}, área média: {dados['area_media']}")
            print("Quantidade de anúncios por código postal:")
            for cp, dados in tabela.qua_cp.items():
                print(f"Código postal {cp}: {dados['total']} anúncios, preço médio: {dados['preco_medio']}, área média: {dados['area_media']}")
        elif opcao == "6":
            if tabela.classificacao():
                print("Classificação de anúncios realizada com sucesso!")
            else:
                print("Não há anúncios válidos para classificação.")
        elif opcao == "7":
            tabela_filtrada = tabela.filtrar_cp()
            print("Filtragem por código postal realizada com sucesso!")
            menu(tabela_filtrada, nivel + 1)
        elif opcao == "8":
            tabela_filtrada = tabela.filtrar_preco()
            print("Filtragem por preço realizada com sucesso!")
            menu(tabela_filtrada, nivel + 1)
        elif opcao == "9":
            tabela_filtrada = tabela.filtrar_area()
            print("Filtragem por área realizada com sucesso!")
            menu(tabela_filtrada, nivel + 1)
        elif opcao == "10":
            tabela_filtrada = tabela.filtrar_comodos()
            print("Filtragem por número de cômodos realizada com sucesso!")
            menu(tabela_filtrada, nivel + 1)
        elif opcao == "11":
            tabela_filtrada = tabela.filtrar_long()
            print("Filtragem por longitude realizada com sucesso!")
            menu(tabela_filtrada, nivel + 1)
        elif opcao == "12":
            tabela_filtrada = tabela.filtrar_lat()
            print("Filtragem por latitude realizada com sucesso!")
            menu(tabela_filtrada, nivel + 1)
        elif opcao == "13":
            tabela.exibir()
        elif opcao == "14":
            tabela.relatorio()
        elif opcao == "0":
            sent = False
            if nivel == 0:
                print("Saindo do programa...")
            else:
                print("Voltando para a base anterior...")
        else:
            print("Opção inválida. Tente novamente.")


if __name__ == "__main__":
    main()