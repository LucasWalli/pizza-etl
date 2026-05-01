<h1 align="center"> Analise de vendas - Pizzaria </h1> 

# Descrição do projeto
Este projeto tem como objetivo realizar uma análise de vendas de uma pizzaria utilizando a metodologia ETL (Extract, Transform, Load). O processo de ETL é fundamental para a manipulação e análise de dados, permitindo extrair informações relevantes, transformá-las em um formato adequado e carregá-las para análise. O projeto envolve a extração de dados brutos, a transformação desses dados para torná-los mais úteis e a carga dos dados processados para análise. A análise de vendas da pizzaria pode fornecer insights valiosos sobre o desempenho do negócio, identificando padrões de vendas, preferências dos clientes e oportunidades de melhoria.


# Tecnologias utilizadas

- Python
- Pandas
- Pathlib
- Power BI


# Estruturas de pastas utilizadas
```
├── PIZZA - ETL
│   ├── data
│   │   ├── processed
│   │   └── raw
│   ├── etl
│   │   ├── __init__.py
│   │   ├── extract.py
│   │   ├── load.py
│   │   └── transform.py
|   ├── notebooks
|   ├── BI
|   │   └──analise.pbix
│   ├── README.md
│   └── requirements.txt
```

# Como rodar o projeto 

1. Clone o repositório
2. Crie um ambiente virtual e ative-o
3. Instale as dependências do projeto utilizando o comando `pip install -r requirements.txt`
4. Rode o script de  `python etl/load.py`, ele já irá chamar as funções de extract e transform, processando os dados brutos e gerando os dados processados.
5. Os dados processados estarão disponíveis na pasta `data/processed`
6. Abra o arquivo `BI/analise.pbix` no Power BI desktop. Atualiza a fonte de dados apontando para o arquivo `data/processed/pizza_sales_processed.csv` gerado no passo anterior, e explote os insights encontrados na análise de vendas da pizzaria. 

# insights encontrados 

- A pizza the classic deluxe foi a mais vendida no período analisado, enquanto a pizza the brie carre foi a menos vendida, coincidentemente é a pizza mais cara, vale a pena o dono avaliar se remove do menu ou faz promoção para aumentar as vendas.

- Os horário com maior incidencia de vendas são 12h 13h e 18h, coincidindo com o horário de almoço e jantar, o dono pode avaliar a promoção da pizza the brie carre nesse horário para estimular as vendas.

- Os meses de maio e julho foram os meses com maior numero de vendas, além disso não houve um padrão claro de sazonalidade, as vendas oscilaram sem tendencia definida ao longo do ano. 

- O ticket médio da pizzaria é de $ 38,31. 


# Autor - [Lucas Walli] - https://github.com/LucasWalli

