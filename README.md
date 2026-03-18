# Weather Analytics

Este projeto foi desenvolvido como um case técnico com o objetivo de construir um pequeno pipeline de dados, desde a coleta até a visualização.

A solução consome dados da API pública Open Meteo, que fornece informações meteorológicas como temperatura, precipitação e velocidade do vento. Esses dados são obtidos via requisição HTTP em Python e posteriormente tratados utilizando a biblioteca Pandas.

Após a extração, os dados passam por um processo de transformação, que inclui a organização em DataFrame, conversão de datas para o formato adequado, tratamento de valores nulos e padronização das colunas. Também foi realizada uma análise crítica da API, adicionando o parâmetro `past_days=7`, permitindo trabalhar não apenas com previsões futuras, mas também com dados históricos recentes.

Os dados tratados são então armazenados em formato CSV dentro da pasta `data/processed`, seguindo uma organização simples de pipeline, separando dados já processados para facilitar futuras análises.

A etapa final consiste na construção de um dashboard no Power BI, onde os dados são transformados em informação visual. O dashboard apresenta a evolução da temperatura ao longo do tempo, a precipitação diária e a velocidade do vento, além de um indicador de média de temperatura e um filtro dinâmico por período, permitindo explorar tanto dados passados quanto projeções futuras.

O arquivo do dashboard (`.pbix`) também está disponível neste repositório para consulta. Além disso, abaixo é possível visualizar uma prévia do resultado final.

![alt text](image.png)

## Dashboard



O projeto foi estruturado de forma simples e organizada, com separação entre as etapas de extração, transformação e carga, visando clareza e facilidade de manutenção.

Para executar o projeto, basta instalar as dependências e rodar o arquivo principal:

pip install -r requirements.txt
python main.py

O arquivo CSV será gerado automaticamente na pasta `data/processed`.

Estrutura do projeto:

````
weather-analytics/
│
├── src/
│   ├── extract.py
│   ├── transform.py
│   ├── load.py
│
├── data/
│   └── processed/
│       └── weather_data_last_7_days.csv
│
├── weather_dashboard.pbix
├── image.png
├── main.py
├── requirements.txt
└── README.md
````

Desenvolvido por Cayan Castro.
