import re
import os
import pandas as pd

with open("paginas.txt", "r", encoding="utf-8") as f:
    texto = f.read()

padrao = re.compile(r'(\d{3}-\d{3}-\d{3}-\d{2})\s+(\d{8,11})')

clientes = []
for cpf, tel in padrao.findall(texto):
    clientes.append({
        "CPF_raw": cpf,
        "Telefone": tel
    })

df_clientes = pd.DataFrame(clientes)
df_clientes["CPF"] = df_clientes["CPF_raw"].str.replace(r"\D", "", regex=True)
df_clientes = df_clientes.drop_duplicates(subset=["CPF"])

pasta = "cpfs_consultados"
arquivos = 0

for nome_arquivo in os.listdir(pasta):
    if nome_arquivo.endswith(".csv"):
        arquivos += 1
        caminho = os.path.join(pasta, nome_arquivo)
        df_api = pd.read_csv(caminho)
        df_api["CPF_norm"] = df_api["CPF"].astype(str).str.replace(r"\D", "", regex=True)
        df_filtrado = df_api[df_api["Valor"] > 100].copy()
        df_merge = df_filtrado.merge(df_clientes, left_on="CPF_norm", right_on="CPF", how="left")
        df_merge = df_merge.drop_duplicates(subset=["CPF_norm"])
        os.makedirs("arquivos_filtrados", exist_ok=True)
        with open(f"arquivos_filtrados/cpfs[{arquivos}].txt", "w", encoding="utf-8") as fp:
            for _ , linha in df_merge.iterrows():
                cpf = linha["CPF_x"].replace(".", "-")
                valor = linha["Valor"]
                tel = linha.get("Telefone", "---")
                fp.write(f"{cpf} - R${valor:.2f} - Tel: {tel}\n")