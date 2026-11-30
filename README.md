# Amsterdam House Price Prediction

Programa em Python, executado no terminal, para explorar anúncios de imóveis de Amsterdam. O usuário navega por um menu e combina ordenações, filtros e estatísticas. As alterações são acumuladas, o que permite extrair dados de grupos específicos de anúncios (por exemplo, apartamentos de 3 cômodos em um código postal e faixa de preço).

## Funcionalidades

- **Processamento da base:** conta anúncios lidos, válidos, inválidos e com dados ausentes.
- **Estatísticas:** médias e maiores/menores valores de preço, área, cômodos e preço/m².
- **Ordenação** por até três critérios (`preco`, `area`, `comodos`, `m2`), cada um em ordem crescente ou decrescente.
- **Filtros acumulativos** por código postal, preço, área, número de cômodos, longitude e latitude.
- **Quantificação:** total de anúncios, preço médio e área média por número de cômodos e por código postal.
- **Classificação:** pontuação de custo relativo de cada anúncio (menor, intermediário ou maior), calculada a partir de preço/m², preço e cômodos.
- **Exibição** dos anúncios no terminal e **relatório** exportado para `relatorio.txt`.

## Pré-requisitos

- Python 3.8 ou superior
- Nenhuma biblioteca externa (usa apenas `csv`, `time` e `math`, da biblioteca padrão)

## Instalação

```bash
git clone https://github.com/josegoms/amsterdam_house_price_prediction_final.git
cd amsterdam_house_price_prediction_final
```

O arquivo `HousingPrices-Amsterdam-August-2021.csv` deve estar na mesma pasta de `main.py`.

## Uso

```bash
python main.py
```

O programa carrega o CSV e abre o menu:

```
Menu de opções:
1. Processar base de dados
2. Calcular médias
3. Calcular maior e menor
4. Ordenar anúncios
5. Quantificar anúncios
6. Classificação de anúncios
7. Filtrar por código postal
8. Filtrar por preço
9. Filtrar por área
10. Filtrar por número de cômodos
11. Filtrar por longitude
12. Filtrar por latitude
13. Exibir anúncios
14. Gerar relatório
0. Sair do programa
```

### Como as alterações se acumulam

Ordenar ou filtrar abre um **novo nível de menu** que trabalha apenas sobre o resultado obtido. A opção `0` volta ao nível anterior (a base completa fica preservada no nível 0). Exemplo de fluxo:

1. Opção `10`: filtrar imóveis entre 3 e 4 cômodos.
2. Opção `8`: filtrar por faixa de preço (agora sobre o resultado anterior).
3. Opção `4`: ordenar por `m2` (asc), depois `preco` (asc) e `area` (desc).
4. Opções `2`, `5` ou `14`: médias, quantificação ou relatório apenas desse grupo.
5. Opção `0` para voltar aos níveis anteriores.

## Base de dados

`HousingPrices-Amsterdam-August-2021.csv` contém anúncios de Amsterdam de agosto de 2021, com as colunas:

| Coluna | Descrição |
|---|---|
| `Address` | Endereço |
| `Zip` | Código postal |
| `Price` | Preço |
| `Area` | Área em m² |
| `Room` | Número de cômodos |
| `Lon` / `Lat` | Longitude e latitude |

Valores `NA` são tratados como ausentes. O preço por m² (`m2`) é calculado pelo programa.

## Estrutura do projeto

```
├── main.py          # carregamento dos dados e menu interativo
├── anuncio.py       # classe Anuncio (dados de um anúncio)
├── plataforma.py    # classe Plataforma (dados da tabela: estatísticas, filtros, ordenação)
└── HousingPrices-Amsterdam-August-2021.csv
```

## Decisões de design

- **`Anuncio`:** métodos que lidam com os dados de um único anúncio, como converter tipos e criar o atributo `m2`.
- **`Plataforma`:** métodos que lidam com a tabela de anúncios, como calcular médias, filtrar, ordenar e gerar relatório.
- **Funções em `main.py`:** interação com o usuário, como o menu.
- **Filtros e ordenação retornam uma nova `Plataforma`**, o que preserva a base original e permite acumular operações por meio de menus aninhados.
- O projeto evoluiu a partir dos anteriores da disciplina e reaproveita boa parte das funções do Projeto 2.
