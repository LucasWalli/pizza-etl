import pandas as pd
from pathlib import Path
from datetime import datetime

def load_data():
    aqui = Path (__file__) #pega o caminho do arquivo atual                   
    raiz = aqui.parent.parent                                           
    order_details = raiz  /'data'/'raw'/'order_details.csv'
    orders = raiz /'data'/'raw'/'orders.csv'
    pizza_types = raiz /'data'/'raw'/'pizza_types.csv'
    pizzas = raiz /'data'/'raw'/'pizzas.csv'         
    return pd.read_csv(order_details, encoding = 'latin-1'), pd.read_csv(orders, encoding = 'latin-1'), pd.read_csv(pizza_types, encoding = 'latin-1'), pd.read_csv(pizzas, encoding = 'latin-1')

if __name__ == "__main__": 
    order_details, orders, pizza_types, pizzas = load_data()
    print(orders.info())
    print(order_details.info())
    print(pizza_types.info())
    print(pizzas.info())





    