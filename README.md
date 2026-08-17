# Pipeline de Sanitização de Dados - Olist (ETL em Python Nativo)

## Descrição do Projeto
Este projeto realiza a ingestão, limpeza e transformação de dados de e-commerce da Olist (`olist_products_dataset.csv` e `olist_orders_dataset.csv`) utilizando exclusivamente módulos nativos da linguagem Python (sem bibliotecas externas como Pandas).

## Estrutura do Repositório
- `data/`: Contém os arquivos de entrada em formato CSV.
- `funcoes.py`: Módulo contendo as funções customizadas encarregadas da sanitização, expressões regulares, tratamento de datas e cálculo de métricas.
- `main.py`: Script principal responsável pela orquestração do pipeline.
- `README.md`: Documentação e reflexão teórica do projeto.

## Como Executar
1. Certifique-se de ter o Python 3.8+ instalado.
2. Mantenha a estrutura de pastas descrita acima.
3. No terminal, execute o comando:
   ```bash
   python main.py