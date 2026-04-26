import pandas as pd
from pathlib import Path


def load_data():
    aqui = Path (__file__) #pega o caminho do arquivo atual                   
    raiz = aqui.parent.parent #pega o caminho atual e sobe um nível, ou seja, para a pasta raiz do projeto              
    order_details = raiz  /'data'/'raw'/'order_details.csv' 
    orders = raiz /'data'/'raw'/'orders.csv'
    pizza_types = raiz /'data'/'raw'/'pizza_types.csv'
    pizzas = raiz /'data'/'raw'/'pizzas.csv'         
    return pd.read_csv(order_details, encoding = 'latin-1'), pd.read_csv(orders, encoding = 'latin-1'), pd.read_csv(pizza_types, encoding = 'latin-1'), pd.read_csv(pizzas, encoding = 'latin-1') #lê os arquivos CSV usando o caminho definido e retorna os dataframes correspondentes, utilizando a codificação 'latin-1' para evitar problemas com caracteres acentuados.

if __name__ == "__main__": #quando o script for executado diretamente, ele irá carregar os dados e imprimir as informações dos dataframes para verificar se foram carregados corretamente.
    order_details, orders, pizza_types, pizzas = load_data() #Carrega os 4 dataframes brutos a partir dos CSVs



    dataframes = { 
        'order_details': order_details,
        'orders': orders,
        'pizza_types': pizza_types,
        'pizzas': pizzas
    }
    for nome, df in dataframes.items():
        print(f"\n DataFrame: {nome}")
        print(df.info())


    