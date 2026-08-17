from funcoes import processar_produtos, processar_pedidos, exibir_relatorio_final

def main():
    # Caminhos para os arquivos dentro da pasta data/
    caminho_produtos = "data/olist_products_dataset.csv"
    caminho_pedidos = "data/olist_orders_dataset.csv"

    print("Iniciando o pipeline de sanitização de dados...")

    # Executa o processamento dos arquivos
    _, totais_prod = processar_produtos(caminho_produtos)
    _, totais_ped = processar_pedidos(caminho_pedidos)

    # Exibe o relatório de status no terminal
    exibir_relatorio_final(totais_prod, totais_ped)

if __name__ == "__main__":
    main()