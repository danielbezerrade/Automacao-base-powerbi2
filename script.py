#### AUTOMAÇÃO - BASE VENDAS

### O PROJETO CONSISTE EM CRIAR UMA AUTOMAÇÃO PARA PREENCHER A PLANILHA ABSE POWER BI COM AS INFORMAÇÕES

import pandas as pd
from pathlib import Path
import shutil

def Executar():
    
    #Identificando a pasta do script 
    pasta_projeto = Path(__file__).parent
    print(f"A pasta do projeto é {pasta_projeto}")

    #Criando as pastas dos projetos
    pasta_dados = pasta_projeto / "Dados"
    pasta_dados.mkdir(exist_ok=True,parents=True)
    print("Pasta dados criada!")
    pasta_atualizado = pasta_projeto / "Dados Atualizados"
    pasta_atualizado.mkdir(exist_ok=True,parents=True)
    print("Pasta dados atualizados criada!")

    #criando os caminhos dos arquivos
    dados_base_powerbi = pasta_dados / "base_power_bi_modelo.xlsx"
    dados_recebido = pasta_dados / "base_recebida_modelo.xlsx"

    arquivo_saida = pasta_atualizado / "base_power_bi_atualizado.xlsx"
    shutil.copy(dados_base_powerbi,arquivo_saida)

    #abrindo os arquivos (excel)
    df_base_powerbi = pd.read_excel(arquivo_saida,sheet_name="Vendas")
    print(f"Base Power Bi aberta!: {df_base_powerbi.shape[0]}")
    df_baserecebida = pd.read_excel(dados_recebido,sheet_name="Vendas")
    print(f"Base excel recebido aberto!: {df_baserecebida.shape[0]}")

    #Verificando colunas em comum
    colunas_iguais = df_base_powerbi.columns.intersection(df_baserecebida.columns)
    print(f"---  Colunas Iguais -----\n{colunas_iguais}")

    #juntando, concatenando, as tabelas
    arquivo_filtrado = df_baserecebida[colunas_iguais]

    df_completo = pd.concat([df_base_powerbi,arquivo_filtrado],ignore_index=True)
    df_completo = df_completo.drop_duplicates(subset=["ID_Venda"])
    

    
    with pd.ExcelWriter(arquivo_saida,engine="openpyxl",if_sheet_exists="replace",mode="a") as writer:
        df_completo.to_excel(writer,sheet_name = "Vendas",index=False)
    print("Base power bi atualizada!")


if __name__ == "__main__":
    Executar()