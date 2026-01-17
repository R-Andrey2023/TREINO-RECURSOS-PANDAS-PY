import pandas as pd

#series - são como colunas de uma tabela - eu posso criá-las por meio de uma lista ou dicionário
# As  séries possuem labels (rótulos), onde se feito a partir de uma lista e se não inserido um segundo
#parametro no método Series(), será automaticamente numérico iniciando de zero.

# a partir de uma lista
lista = [1,2,3]
serie1 = pd.Series(lista)


#a partir de um dicionário
#quando criada a série a partir de um dict, a chave será a label da série

dicionario = {"num1": 1, "num2": 2, "num3": 3}
serie2 = pd.Series(dicionario)


#caso eu queira apenas alguns item de um dicionario, basta inserilos em uma lista no segundo parâmetro:

serie3 = pd.Series(dicionario, index = ["num1", "num2"])


#DATAFRAMES - ENQUANTO UMA SÉRIE É UMA COLUNA UNIDIMENSIONAL, OS DATAFRAMES REPRESENTA TODA A COLUNA MULTIDIMENSIONAL
#Criando um data frame a partir de um dicionário de listas
dictExample = {
    "Nomes": ["Andrey", "Simone", "Mica"],
    "idade": [32,29,15]
}
dataframe1 = pd.DataFrame(dictExample)


#você consegue altear os índices das linhas pelo parametro index, assim como nas séries.
#Você acessa as linhas pelo atributo loc.
#Acessando uma linha apenas.
pesquisa1 = dataframe1.loc[0]
#Acessando mais de uma linha
pesquisa2 = dataframe1.loc[[1,2]]


#CARREGAR ARQUIVOS EM UM DATAFRAME EM PANDAS
tabela = pd.read_csv("data.csv")
tabela.to_string() # O método to_string é utilizado para mostrar todo o data frame, do contrário, somente
                          # aparecerão os cinco primeiros e os cinco últimos rows

#MAX_ROWS: A QUANTIDADE DE LINHAS QUE O SISTEMA PERMITE PARA QUE SEJAM RETORNADOS TODAS AS LINHAS É DADA POR:

qtd_linhas_sistema = pd.options.display.max_rows  #Você pode alterar esse valor para permitir que sejam visualizados
                                                   #mais dados.

tabela.head(10) #Esse código faz com que você possa visualizar os primeiros 10 elementos
                # Se o número de colunas não for especificado, o print retornará as cinco primeiras colunas

tabela.tail(10) # O método tail faz o oposto do head, apresenta os cabeçalhos e um determinado numero de colunas
                #contado da última.
#IMPORTANDO ARQUIVO JSON

arquivo = pd.read_json('data.json')

#Obs> um dicionário contendo dicionarios também pode ser convertido em dataframe seguindo as mesmas regras das séries

exemplo2 = {
    1 : {1: 10, 2: 20, 3: 30}, 
    2 : {1: 15, 2: 25, 3: 35}
}

#Quando o dataframe é formado a partir de um dicionario de dicionarios, as chaves dos dicionarios internos precisam
#ter rigorosamente os mesmos valores, caso contrário, isso gerará um NaN nas posições em que tais chaves difiram.

dataframe2 = pd.DataFrame(exemplo2)
dataframe2
dataframe2.info() #O método info retorna algumas infomaçoes resumidas do data frame como numero de itens por
                        #coluna, se possuem valores nulos, tipo de dado e etc.

#tratamento de arquivos com valores nulos - na maioria dos casos e a depender do tamanho do conjunto de dados
#a melhor opção é apagar as linhas que contenham valores nulos. isso pode ser feito com o método dropna():

novo_arquivo = arquivo.dropna() 
novo_arquivo = arquivo.dropna(subset=["Duration"])  #Dessa forma, voce é mais preciso quanto a posição do valor nulo               



#Outra maneira de tratar linhas que contenham valores nulos é preencher com valores com o método fillna

novo_arquivo2 = arquivo.fillna(130)
print(novo_arquivo2.info()) 
#posso ainda especificar a coluna onde quero realizar o preenchimento.
novo_arquivo.fillna({"Duration": 60}, inplace = True)

#uma boa prática do data analyzes é usar média, moda ou mediana.  pandas possuem estes metodos: mean, median e mode

#TRATAMENTO DE DADOS NO FORMATO ERRADO
#Use o método To_datetime() para converter dados que estão como string para data

#novo_arquivo = pd.to_datetime(novo_arquivo["Date"], format="mixed") #aqui é so decoreba mesmo kkkk

pessoas = {
    "nome": ["Simone", "Mica", "Tia Ane", "Mica"],
    "idade": [29, 15, 34, 15],
    "profissao": ["Professora", "Estudante", "ass. social", "Estudante"]
}
