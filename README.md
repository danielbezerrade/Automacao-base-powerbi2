# Automacao-base-powerbi2
Automação em Python para atualização de base de vendas no Power BI. O script integra dados de arquivos Excel, valida colunas, realiza concatenação e remove duplicidades. Utiliza Pandas e OpenPyXL para garantir eficiência, reduzir erros manuais e otimizar o processo de atualização de dados.


# 📊 Automação de Base de Vendas para Power BI

## 🚀 Objetivo do Projeto

Este projeto tem como objetivo automatizar o processo de atualização de uma base de dados utilizada no Power BI.

A automação:

* Lê uma base modelo (Power BI)
* Lê uma base recebida (nova)
* Identifica colunas em comum
* Junta os dados
* Remove duplicidades
* Atualiza automaticamente o arquivo final

---

## 📁 Estrutura de Pastas

```
📂 projeto/
│
├── 📂 Dados/
│   ├── base_power_bi_modelo.xlsx
│   └── base_recebida_modelo.xlsx
│
├── 📂 Dados Atualizados/
│   └── base_power_bi_atualizado.xlsx
│
└── script.py
```

---

## ⚙️ Tecnologias Utilizadas

* Python
* Pandas
* OpenPyXL
* Pathlib
* Shutil

---

## 🔄 Fluxo da Automação

1. Identifica a pasta do projeto
2. Cria as pastas necessárias (caso não existam)
3. Copia a base modelo para gerar o arquivo de saída
4. Lê os arquivos Excel
5. Identifica colunas em comum entre as bases
6. Filtra apenas as colunas compatíveis
7. Concatena os dados
8. Remove duplicidades com base no `id_venda`
9. Atualiza a aba "Vendas" no arquivo final

---

## 📌 Trecho Principal do Código

```python
with pd.ExcelWriter(
    arquivo_saida,
    engine="openpyxl",
    if_sheet_exists="replace",
    mode="a"
) as writer:
    df_completo.to_excel(writer, sheet_name="Vendas", index=False)
```

### 🔍 Explicação

* `mode="a"` → abre o arquivo existente sem apagar
* `if_sheet_exists="replace"` → substitui apenas a aba "Vendas"
* `engine="openpyxl"` → permite editar arquivos Excel existentes

---

## 🧠 Lógica de Tratamento de Dados

### ✔️ Colunas em comum

```python
colunas_iguais = df_base_powerbi.columns.intersection(df_baserecebida.columns)
```

Garante que apenas colunas compatíveis sejam utilizadas.

---

### ✔️ Remoção de duplicados

```python
df_completo = df_completo.drop_duplicates(subset=["id_venda"])
```

Evita registros duplicados na base final.

---

## 📊 Logs e Monitoramento

O script exibe informações importantes:

* Caminho do projeto
* Quantidade de linhas carregadas
* Colunas em comum
* Status da atualização

Exemplo:

```
Base Power Bi aberta!: 150
Base excel recebido aberto!: 50
--- Colunas Iguais ---
['id_venda', 'produto', 'valor']
Base power bi atualizada!
```

---

## ✅ Pontos Fortes

* Organização de pastas automática
* Código reutilizável
* Tratamento de inconsistência de colunas
* Evita duplicidade de dados
* Atualiza apenas a aba necessária (sem quebrar o arquivo)

---

## ⚠️ Possíveis Melhorias

* Validação de arquivos (existência antes de ler)
* Tratamento de erros (`try/except`)
* Log estruturado (ex: logging)
* Validação de tipos de dados
* Agendamento automático (ex: cron ou Task Scheduler)

---

## ▶️ Como Executar

1. Coloque os arquivos na pasta `Dados`
2. Execute o script:

```bash
python script.py
```

3. O arquivo atualizado será gerado em:

```
Dados Atualizados/base_power_bi_atualizado.xlsx
```

---

## 📌 Conclusão

Este projeto resolve um problema comum de negócio: atualização manual de bases de dados.

A automação garante:

* Mais produtividade
* Menos erro humano
* Integração mais eficiente com Power BI

---

## 👨‍💻 Autor

Projeto desenvolvido como prática de automação e engenharia de dados com Python.
