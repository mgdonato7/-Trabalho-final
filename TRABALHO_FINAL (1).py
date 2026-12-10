import streamlit as st
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="Alunos do Ensino Médio em Cursos Técnicos",
    page_icon="📊",
    layout="wide"
)

# TÍTULO DO APLICATIVO
st.title("📊 Alunos do Ensino Médio em Cursos Técnicos")
st.write(
    "Análise dos percentuais de alunos do ensino médio da rede pública "
    "que estão matriculados em cursos técnicos, por estado e região."
)

# DADOS ORIGINAIS
dados_brutos = """PI,Nordeste,52.4
PB,Nordeste,34.1
ES,Sudeste,33.7
PR,Sul,28.5
RN,Nordeste,23.7
CE,Nordeste,20.6
BA,Nordeste,20.4
MA,Nordeste,17.0
SP,Sudeste,14.8
SC,Sul,14.3
RS,Sul,14.2
AC,Norte,12.2
MG,Sudeste,11.8
PE,Nordeste,11.1
AL,Nordeste,10.9
RJ,Sudeste,10.4
RR,Norte,8.9
TO,Norte,8.7
RO,Norte,7.7
SE,Nordeste,7.7
AM,Norte,7.6
MT,Centro-Oeste,7.4
GO,Centro-Oeste,7.2
MS,Centro-Oeste,6.5
PA,Norte,6.5
AP,Norte,6.2"""

media_brasil = 15.4

# ESTRUTURAÇÃO DOS DADOS
dados = {}
for linha in dados_brutos.splitlines():
    sigla, regiao, percentual = linha.split(",")
    dados[sigla] = {
        "regiao": regiao,
        "percentual": float(percentual)
    }

# RANKING DOS ESTADOS
lista = []
for sigla in dados:
    lista.append((dados[sigla]["percentual"], sigla))

lista.sort(reverse=True)
top10 = lista[:10]

# CÁLCULO DAS MÉDIAS REGIONAIS
soma = {}
quantidade = {}

for sigla in dados:
    regiao = dados[sigla]["regiao"]

    if regiao not in soma:
        soma[regiao] = 0
        quantidade[regiao] = 0

    soma[regiao] += dados[sigla]["percentual"]
    quantidade[regiao] += 1

medias = {}
for regiao in soma:
    medias[regiao] = soma[regiao] / quantidade[regiao]

melhor_regiao = max(medias, key=medias.get)

acima = []
for sigla in dados:
    if (
        dados[sigla]["regiao"] == melhor_regiao
        and dados[sigla]["percentual"] > media_brasil
    ):
        acima.append(sigla)

# RESUMO
st.header("Visão geral")

col1, col2, col3 = st.columns(3)
col1.metric("Estados analisados", len(dados))
col2.metric("Média nacional", f"{media_brasil:.1f}%")
col3.metric("Região com maior média", melhor_regiao)

st.divider()

# RANKING TOP 10
st.header("Top 10 estados")
st.caption("Estados com os maiores percentuais de alunos em cursos técnicos.")

ranking = [
    {"Posição": posicao, "Estado": sigla, "Percentual": f"{percentual:.1f}%"}
    for posicao, (percentual, sigla) in enumerate(top10, start=1)
]
st.dataframe(ranking, hide_index=True, use_container_width=True)

# GRÁFICO DO TOP 10
siglas = [sigla for percentual, sigla in top10]
valores = [percentual for percentual, sigla in top10]

fig, ax = plt.subplots(figsize=(9, 5))
ax.barh(siglas, valores, color="steelblue")
ax.invert_yaxis()
ax.axvline(
    media_brasil,
    color="red",
    linestyle="--",
    label="Média do Brasil (15,4%)"
)
ax.set_title(
    "Top 10 estados - alunos do ensino médio em curso técnico (2024)"
)
ax.set_xlabel("% dos alunos do ensino médio da rede pública")
ax.set_ylabel("Estado")
ax.legend()
fig.tight_layout()

st.pyplot(fig, use_container_width=True)
plt.close(fig)

st.divider()

# MÉDIAS REGIONAIS
st.header("Média por região")

medias_ordenadas = sorted(
    medias.items(),
    key=lambda item: item[1],
    reverse=True
)

tabela_medias = [
    {"Região": regiao, "Média": f"{media:.1f}%"}
    for regiao, media in medias_ordenadas
]
st.dataframe(tabela_medias, hide_index=True, use_container_width=True)

# RESPOSTA FINAL DA ANÁLISE
st.header("Conclusão")
st.success(
    f"A região com maior média é {melhor_regiao} "
    f"({medias[melhor_regiao]:.1f}%)."
)
st.write(
    f"{len(acima)} dos {quantidade[melhor_regiao]} estados dessa região "
    f"estão acima da média do Brasil ({media_brasil:.1f}%): "
    f"{', '.join(acima) if acima else 'nenhum'}."
)

st.caption("Fonte: dados fornecidos no código original do projeto.")
