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

        #Calcular preço por metro quadrado
        if self.area and self.preco:
            self.m2 = self.preco / self.area
        else:
            self.m2 = None