import csv
import re
from datetime import datetime

# --- ENCAPSULAMENTO / FUNÇÕES CUSTOMIZADAS ---

def limpar_texto_categoria(texto: str) -> str:
    """
    Etapa 2: Padronização de Strings e Regex.
    Converte para minúsculas, remove espaços sobressalentes e caracteres especiais.
    """
    if not texto:
        return "sem categoria"
    
    # Converte para minúsculas e remove espaços das extremidades
    texto_limpo = texto.lower().strip()
    
    # Expressão Regular (re): Mantém apenas letras, números, sublinhados e espaços
    texto_limpo = re.sub(r'[^a-z0-9_\s]', '', texto_limpo)
    
    # Remove múltiplos espaços contínuos
    texto_limpo = re.sub(r'\s+', ' ', texto_limpo)
    
    return texto_limpo if texto_limpo else "sem categoria"


def processar_produtos(caminho_csv: str):
    """
    Etapa 1 e 2: Validação e Tratamento de Ausentes + Padronização de Strings para Produtos.
    """
    produtos_tratados = []
    totais = {
        "linhas_processadas": 0,
        "categorias_nulas": 0,
        "dimensoes_nulas": 0
    }

    with open(caminho_csv, mode='r', encoding='utf-8') as arquivo:
        leitor = csv.DictReader(arquivo)
        
        for linha in leitor:
            totais["linhas_processadas"] += 1
            
            # 1. Tratamento da Categoria
            cat_original = linha.get('product_category_name', '')
            if not cat_original or cat_original.strip() == '':
                totais["categorias_nulas"] += 1
                linha['product_category_name'] = "sem categoria"
            else:
                linha['product_category_name'] = limpar_texto_categoria(cat_original)

            # 2. Tratamento das Dimensões Físicas (Imputação de 0.0)
            # Justificativa: Evita descarte desnecessário mantendo integridade dos dados numéricos.
            dimensoes = ['product_weight_g', 'product_length_cm', 'product_height_cm', 'product_width_cm']
            teve_nulo_dimensao = False
            
            for col in dimensoes:
                val = linha.get(col)
                if val is None or val.strip() == '':
                    linha[col] = 0.0
                    teve_nulo_dimensao = True
                else:
                    linha[col] = float(val)

            if teve_nulo_dimensao:
                totais["dimensoes_nulas"] += 1

            produtos_tratados.append(linha)

    return produtos_tratados, totais


def processar_pedidos(caminho_csv: str):
    """
    Etapa 3 e 4: Lógica de Regras de Negócio e Formatação Temporal (Datetime).
    """
    pedidos_tratados = []
    totais = {
        "linhas_processadas": 0,
        "pedidos_cancelados": 0,
        "entregas_nulas_cancelados": 0,
        "entregas_nulas_outros": 0,
        "datas_aprovacao_formatadas": 0
    }

    with open(caminho_csv, mode='r', encoding='utf-8') as arquivo:
        leitor = csv.DictReader(arquivo)

        for linha in leitor:
            totais["linhas_processadas"] += 1
            status = linha.get('order_status', '').lower().strip()
            data_entrega = linha.get('order_delivered_customer_date', '').strip()

            if status == 'canceled':
                totais["pedidos_cancelados"] += 1

            # Validação da regra dos pedidos cancelados
            if not data_entrega:
                if status == 'canceled':
                    totais["entregas_nulas_cancelados"] += 1
                else:
                    totais["entregas_nulas_outros"] += 1

            # Formatação Temporal com módulo datetime (YYYY-MM-DD -> DD/MM/YYYY)
            data_aprovacao = linha.get('order_approved_at', '').strip()
            if data_aprovacao:
                try:
                    dt_obj = datetime.strptime(data_aprovacao, "%Y-%m-%d %H:%M:%S")
                    linha['order_approved_at_formatted'] = dt_obj.strftime("%d/%m/%Y")
                    totais["datas_aprovacao_formatadas"] += 1
                except ValueError:
                    linha['order_approved_at_formatted'] = "Data Inválida"
            else:
                linha['order_approved_at_formatted'] = "Não Aprovado"

            pedidos_tratados.append(linha)

    return pedidos_tratados, totais


def exibir_relatorio_final(totais_produtos: dict, totais_pedidos: dict):
    """
    Etapa 5: Relatório de Status Manual no Terminal.
    """
    print("\n" + "="*55)
    print("      RELATÓRIO DE STATUS DA SANITIZAÇÃO DE DADOS")
    print("="*55)
    
    print("\n[DATASET: PRODUTOS]")
    print(f" • Total de linhas processadas: {totais_produtos['linhas_processadas']}")
    print(f" • Categorias vazias preenchidas ('sem categoria'): {totais_produtos['categorias_nulas']}")
    print(f" • Registros com dimensões físicas nulas imputadas: {totais_produtos['dimensoes_nulas']}")

    print("\n[DATASET: PEDIDOS]")
    print(f" • Total de pedidos processados: {totais_pedidos['linhas_processadas']}")
    print(f" • Total de pedidos cancelados identificados: {totais_pedidos['pedidos_cancelados']}")
    print(f" • Entregas nulas associadas a cancelamentos: {totais_pedidos['entregas_nulas_cancelados']}")
    print(f" • Entregas nulas em outros status: {totais_pedidos['entregas_nulas_outros']}")
    print(f" • Datas de aprovação reformatadas (DD/MM/YYYY): {totais_pedidos['datas_aprovacao_formatadas']}")
    
    print("\n" + "="*55)
    print("               PIPELINE CONCLUÍDO COM SUCESSO")
    print("="*55 + "\n")