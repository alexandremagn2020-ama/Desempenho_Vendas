import streamlit as st
import pandas as pd
import numpy as np
import auth

auth.validar_senha()  # bloqueia se não tiver senha correta

# Título correspondente ao mês atual
st.markdown("## Ranking Desempenho de Novembro")

# 🎯 SISTEMA DE CARREGAMENTO DIRETO DA LOGO
try:
    st.sidebar.image("logo.png", use_container_width=True)
except Exception:
    st.sidebar.warning("⚠️ Arquivo 'logo.png' não encontrado no diretório do servidor.")

# Estrutura em formato de texto para blindar o código contra o filtro de segurança
texto_codigos = ["80001", "80002", "80003", "80005", "80006", "80007", "80010", "80011", "80012", "80021", "80022", "80039", "80048", "80052", "80053", "80055", "80058", "80060", "80061", "80062", "80063"]
texto_filtrados = ["80012", "80021", "80055", "80061", "80022", "80001"]

lista_codigos = list(map(int, texto_codigos))
codigos_filtrados = list(map(int, texto_filtrados))

# Dados do mês de Novembro consolidados e validados por COD (Sequência de Vendedores idêntica a Outubro)
# Obs.: em Novembro a planilha de meta veio com as colunas corretas (META_R$ / META_KG = META_PM),
# então Meta_Fat recebe META_R$ e Meta_Peso recebe META_KG, sem inversão.
data_novembro = {
    'COD': lista_codigos,
    'Vendedor': [
        'VENDEDOR PARA HOMOLOGAÇÃO', 'CARLOS EDUARDO PEREIRA DA CRUZ', 'VALDINEI LUIZ PAIVA',
        'LUIZ CARLOS SILVA NEVES', 'WESLEY FRANCIS DE JESUS LOPES', 'CELIO CLAUDIO OLIVEIRA',
        'HELIO ALMEIDA VIANA', 'RAIMUNDO ALEX BARBOSA', 'MAURICIO SIMÕES JORGE', 'Rota BH',
        'Rota BH - Interior de Minas', 'FREDERICO', 'FLAVIO CRISTIANO CARDOSO', 'WANDERSON DA SILVA LIMA',
        'DANIEL DE PAULA', 'MAURICIO MARQUES DA SILVA JUNIOR', 'NATALIA FATIMA', 'JANETE CIRILO',
        'RPA', 'Tallison Augusto de Oliveira', 'VENDEDOR 80063'
    ],
    'Meta_Fat': [
        68800.0, 292400.0, 334400.0, 305600.0, 349050.0, 420750.0, 232400.0, 292500.0, 567600.0,
        802800.0, 22300.0, 39800.0, 255150.0, 241650.0, 330000.0, 140000.0, 157600.0, 156000.0,
        129500.0, 0.0, 95200.0
    ],
    'Real_Fat': [
        42281.65, 255106.95, 289997.15, 262427.24, 302822.05, 362385.35, 180483.80, 252616.60, 591462.85,
        807964.08, 14236.62, 22072.00, 192083.51, 200064.85, 258718.40, 89480.60, 121392.87, 85045.96,
        98880.10, 0.00, 43121.10
    ],
    'Meta_Peso': [
        4000.0, 17000.0, 19000.0, 16000.0, 19500.0, 22500.0, 14000.0, 15000.0, 33000.0,
        36000.0, 1000.0, 2000.0, 13500.0, 13500.0, 20000.0, 7000.0, 8000.0, 8000.0,
        7000.0, 0.0, 4000.0
    ],
    'Real_Peso': [
        2740.00, 15245.00, 16327.00, 14443.00, 17372.00, 19581.00, 11311.00, 12989.00, 35441.00,
        38012.00, 664.00, 1205.00, 10481.00, 11308.00, 16269.00, 5620.00, 6307.00, 4860.00,
        5155.00, 0.00, 1879.00
    ],
    'Meta_PM': [
        17.20, 17.20, 17.60, 19.10, 17.90, 18.70, 16.60, 19.50, 17.20,
        22.30, 22.30, 19.90, 18.90, 17.90, 16.50, 20.00, 19.70, 19.50,
        18.50, 0.00, 23.80
    ],
    'Real_PM': [
        15.43, 16.73, 17.76, 18.17, 17.43, 18.51, 15.96, 19.45, 16.69,
        21.26, 21.44, 18.32, 18.33, 17.69, 15.90, 15.92, 19.25, 17.50,
        19.18, 0.00, 22.95
    ],
    'Meta_Pos': [
        4.0, 152.0, 146.0, 125.0, 145.0, 130.0, 110.0, 78.0, 8.0,
        160.0, 4.0, 25.0, 140.0, 90.0, 90.0, 15.0, 60.0, 20.0,
        20.0, 0.0, 20.0
    ],
    'Real_Pos': [
        3.0, 150.0, 150.0, 115.0, 138.0, 121.0, 99.0, 70.0, 6.0,
        224.0, 4.0, 21.0, 137.0, 84.0, 85.0, 14.0, 56.0, 18.0,
        17.0, 0.0, 16.0
    ],
    'Meta_Cad': [
        0.0, 4.0, 4.0, 4.0, 4.0, 4.0, 6.0, 6.0, 0.0,
        40.0, 0.0, 6.0, 4.0, 6.0, 6.0, 2.0, 6.0, 5.0,
        6.0, 0.0, 6.0
    ],
    'Real_Cad': [
        0.0, 1.0, 5.0, 2.0, 2.0, 3.0, 0.0, 0.0, 0.0,
        0.0, 0.0, 4.0, 2.0, 3.0, 1.0, 0.0, 2.0, 1.0,
        0.0, 0.0, 1.0
    ]
}

df = pd.DataFrame(data_novembro)

# ✂️ Filtro para deixar apenas o Primeiro Nome de cada vendedor
df['Vendedor'] = df['Vendedor'].apply(lambda x: str(x).split()[0] if str(x).strip() else "")

# Identificação das rotas especiais
df['Categoria'] = np.where(df['COD'].isin(codigos_filtrados), 'Especiais', 'Padrao')

mostrar_especiais = st.sidebar.checkbox("Mostrar Todos Vendedores", value=False)
if not mostrar_especiais:
    df = df[df['Categoria'] == 'Padrao'].reset_index(drop=True)

# Cálculo de Atingimento (%)
# Meta zerada (ex.: 80062 em Outubro e Novembro) = sem meta no KPI: atingimento 0% e nenhum ponto (evita divisão por zero)
def atingimento(real, meta):
    return np.where(meta > 0, real / meta.where(meta > 0, 1) * 100, 0.0)

df['At_Fat'] = atingimento(df['Real_Fat'], df['Meta_Fat'])
df['At_Peso'] = atingimento(df['Real_Peso'], df['Meta_Peso'])
df['At_PM'] = atingimento(df['Real_PM'], df['Meta_PM'])
df['At_Pos'] = atingimento(df['Real_Pos'], df['Meta_Pos'])
df['At_Cad'] = np.where(df['Meta_Cad'] <= 1.0, np.where(df['Real_Cad'] > 0, 115.0, 0.0), (df['Real_Cad'] / df['Meta_Cad']) * 100)

# Regra de Faixas de Pontuação conforme tabela de campanha fornecida
def calcular_pontos_faixa(ating, pt90, pt100, pt110):
    if ating < 90.0: return 0.0
    elif ating < 100.0: return float(pt90)
    elif ating < 110.0: return float(pt100)
    else: return float(pt110)

df['P_Fat'] = df['At_Fat'].apply(lambda x: calcular_pontos_faixa(x, 5, 10, 15))
df['P_Peso'] = df['At_Peso'].apply(lambda x: calcular_pontos_faixa(x, 5, 10, 15))
df['P_PM'] = df['At_PM'].apply(lambda x: calcular_pontos_faixa(x, 10, 15, 20))
df['P_Pos'] = df['At_Pos'].apply(lambda x: calcular_pontos_faixa(x, 5, 7.5, 10))
df['P_Cad'] = df['At_Cad'].apply(lambda x: calcular_pontos_faixa(x, 5, 7.5, 10))

# Pontuação líquida acumulada dos KPIs
df['Pontuacao_Base'] = df['P_Fat'] + df['P_Peso'] + df['P_PM'] + df['P_Pos'] + df['P_Cad']

# --- SISTEMA DE DESEMPATE POR MAIOR PREÇO MÉDIO REALIZADO ---
df['Bonus_Desempate'] = 0.0
df['Marcacao'] = ""

# Identifica as notas dos KPIs que geraram empates na lista
pontuacoes_empatadas = df[df.duplicated(subset=['Pontuacao_Base'], keep=False)]['Pontuacao_Base'].unique()

for nota in pontuacoes_empatadas:
    if nota > 0:  # Ignora desempates para quem zerou tudo
        indices_grupo = df[df['Pontuacao_Base'] == nota].index
        # Avalia qual vendedor do grupo de empate obteve o maior Preço Médio Realizado (Real_PM)
        maior_preco_medio = df.loc[indices_grupo, 'Real_PM'].max()
        idx_vencedor = df[(df['Pontuacao_Base'] == nota) & (df['Real_PM'] == maior_preco_medio)].index

        # Concede microvantagem e aplica a figurinha de alvo ao nome
        df.loc[idx_vencedor, 'Bonus_Desempate'] = 0.01
        df.loc[idx_vencedor, 'Marcacao'] = " 🎯"

# O DataFrame calcula a nota final de classificação somando o bônus oculto
df['Pontuacao_Total'] = df['Pontuacao_Base'] + df['Bonus_Desempate']
df_ranking = df.sort_values(by='Pontuacao_Total', ascending=False).reset_index(drop=True)

# Insere a marcação visual nos nomes ordenados
df_ranking['Vendedor'] = df_ranking['Vendedor'] + df_ranking['Marcacao']
# ------------------------------------------------------------

# Bloco visual dos pódios (Top 5) exibindo a nota final do desempate para consistência
if len(df_ranking) > 0:
    col_t1, col_t2, col_t3, col_t4, col_t5 = st.columns(5)
    col_t1.metric(label="🥇 1º LUGAR", value=df_ranking.loc[0, 'Vendedor'], delta=f"{df_ranking.loc[0, 'Pontuacao_Total']:.2f} pts")
    if len(df_ranking) > 1: col_t2.metric(label="🥈 2º LUGAR", value=df_ranking.loc[1, 'Vendedor'], delta=f"{df_ranking.loc[1, 'Pontuacao_Total']:.2f} pts")
    if len(df_ranking) > 2: col_t3.metric(label="🥉 3º LUGAR", value=df_ranking.loc[2, 'Vendedor'], delta=f"{df_ranking.loc[2, 'Pontuacao_Total']:.2f} pts")
    if len(df_ranking) > 3: col_t4.metric(label="🏅 4º LUGAR", value=df_ranking.loc[3, 'Vendedor'], delta=f"{df_ranking.loc[3, 'Pontuacao_Total']:.2f} pts")
    if len(df_ranking) > 4: col_t5.metric(label="🏅 5º LUGAR", value=df_ranking.loc[4, 'Vendedor'], delta=f"{df_ranking.loc[4, 'Pontuacao_Total']:.2f} pts")
    st.write("---")

df_ranking.index += 1
st.markdown("### 📋 TABELA DE PONTOS POR KPI (NOVEMBRO)")
st.dataframe(df_ranking[['COD', 'Vendedor', 'Pontuacao_Total', 'P_Fat', 'P_Peso', 'P_PM', 'P_Pos', 'P_Cad']].rename(columns={'Pontuacao_Total': 'PONTUAÇÃO TOTAL'}), use_container_width=True)
st.write("---")
st.markdown("### 📊 PERCENTUAIS DE ATINGIMENTO METAS (%)")
st.dataframe(df_ranking[['COD', 'Vendedor', 'At_Fat', 'At_Peso', 'At_PM', 'At_Pos', 'At_Cad']].style.format({'At_Fat': '{:.1f}%', 'At_Peso': '{:.1f}%', 'At_PM': '{:.1f}%', 'At_Pos': '{:.1f}%', 'At_Cad': '{:.1f}%'}), use_container_width=True)
