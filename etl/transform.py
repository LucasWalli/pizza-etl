import pandas as pd
from extract import load_data #importa a função load_data do arquivo extract para carregar os dados


def transform_data(order_details, orders, pizza_types, pizzas):
    orders['date'] = pd.to_datetime(orders['date'], format='%Y-%m-%d') #transforma a coluna date em datetime
    orders['hour'] = pd.to_datetime(orders['time'], format='%H:%M:%S').dt.hour #extrai a hora da coluna time e cria uma nova coluna hour
    df1= pd.merge(order_details, orders,  on='order_id', how='inner')# join entre order_details e orders usando a coluna order_id como chave.
    df2= pd.merge(df1, pizzas, on='pizza_id', how='inner')#join entre o resultado do primeiro merge e o df pizzas usando a coluna pizza_id como chave.
    df_final= pd.merge(df2, pizza_types, on='pizza_type_id', how='inner')#join entre o resultado do segundo merge e o df pizza_types usando a coluna pizza_type_id como chave.
    df_final ['revenue'] = df_final['quantity'] * df_final['price'] #cria uma nova coluna revenue multiplicando a quantidade pela preço
    return order_details, orders, pizza_types, pizzas, df_final #retorna os dataframes transformados, como o orders com as colunas date e hour transformadas. 


if __name__ == "__main__":
    order_details, orders, pizza_types, pizzas = load_data() #Carrega os 4 dataframes brutos a partir dos CSVs
    order_details, orders, pizza_types, pizzas, df_final = transform_data(order_details, orders, pizza_types, pizzas) #aplica as trasnformações e retorna os dataframes transformados
    

    print(df_final.head())
    print(df_final.columns.tolist())
    print(df_final.shape)