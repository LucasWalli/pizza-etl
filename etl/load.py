import pandas as pd
from pathlib import Path
from extract import load_data #importa a função load_data do arquivo extract para carregar os dados
from transform import transform_data #importa a função transform_data do arquivo transform para transformar os dados

def save_data(df_final):
    aqui = Path(__file__) #pega o caminho do arquivo atual load.py
    raiz = aqui.parent.parent #um parent para subir para etl e outro parent para subir para o diretório raiz do projeto, pizza-etl.
    caminho = raiz / 'data' / 'processed' / 'pizza_sales_processed.csv' #define o caminho em que o arquivo processado será salvo, dentro da pasta data/processed com o nome pizza_sales_processed.csv
    df_final.to_csv(caminho, index=False, decimal= ',') #salva o dataframe final como um arquivo CSV sem incluir o índice
    print(f'Arquivo salvo em {caminho}') #imprime uma mensagem indicando onde o arquivo foi salvo

if __name__ == "__main__":
    order_details, orders, pizza_types, pizzas = load_data() #Carrega os 4 dataframes brutos a partir dos CSVs
    order_details, orders, pizza_types, pizzas, df_final = transform_data(order_details, orders, pizza_types, pizzas) #aplica as trasnformações e retorna os dataframes transformados
    save_data(df_final) #salva o dataframe final como um arquivo CSV processado
