import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# ── Configuração da página ──────────────────────────────────────────────────
st.set_page_config(
    page_title="Dashboard PRF – Acidentes 2023",
    page_icon="🚗",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── CSS customizado ─────────────────────────────────────────────────────────
st.markdown("""
<style>
    .metric-card {
        background: #1e1e2e;
        border-radius: 12px;
        padding: 20px;
        border-left: 4px solid;
        margin-bottom: 8px;
    }
    .metric-card h3 { margin: 0; font-size: 14px; color: #aaa; }
    .metric-card h1 { margin: 4px 0 0; font-size: 32px; font-weight: 700; }
    .red   { border-color: #ff4b4b; color: #ff4b4b; }
    .orange{ border-color: #ffa500; color: #ffa500; }
    .blue  { border-color: #4b8bff; color: #4b8bff; }
    .green { border-color: #21c55d; color: #21c55d; }
</style>
""", unsafe_allow_html=True)

# ── Carregar dados ───────────────────────────────────────────────────────────
@st.cache_data
def load_data():
    df = pd.read_csv("acidentes_prf_2023.csv", parse_dates=["data"])
    return df

df = load_data()

# ── Sidebar – Filtros ────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## 🚔 PRF")
    st.title("🔍 Filtros")

    estados_disponiveis = sorted(df["estado"].unique())
    estados_sel = st.multiselect("Estado", estados_disponiveis, default=estados_disponiveis)

    periodos_disponiveis = df["periodo"].unique().tolist()
    periodos_sel = st.multiselect("Período do dia", periodos_disponiveis, default=periodos_disponiveis)

    meses = st.slider("Meses", 1, 12, (1, 12))

    st.markdown("---")
    st.caption("Dados simulados baseados no padrão PRF (2023)")
    st.caption("Projeto: [github.com/Giovanni3446](https://github.com/Giovanni3446)")

# ── Aplicar filtros ──────────────────────────────────────────────────────────
mask = (
    df["estado"].isin(estados_sel) &
    df["periodo"].isin(periodos_sel) &
    df["mes"].between(meses[0], meses[1])
)
dff = df[mask]

# ── Header ───────────────────────────────────────────────────────────────────
st.markdown("##  Dashboard PRF — Acidentes em Rodovias Federais (2023)")
st.markdown(f"Exibindo **{len(dff):,}** registros após os filtros aplicados.")
st.markdown("---")

# ── KPIs ─────────────────────────────────────────────────────────────────────
k1, k2, k3, k4 = st.columns(4)
with k1:
    st.markdown(f"""<div class="metric-card red">
        <h3>Total de Acidentes</h3><h1>{len(dff):,}</h1></div>""", unsafe_allow_html=True)
with k2:
    st.markdown(f"""<div class="metric-card orange">
        <h3>Óbitos</h3><h1>{dff["mortos"].sum():,}</h1></div>""", unsafe_allow_html=True)
with k3:
    st.markdown(f"""<div class="metric-card blue">
        <h3>Feridos Graves</h3><h1>{dff["feridos_graves"].sum():,}</h1></div>""", unsafe_allow_html=True)
with k4:
    st.markdown(f"""<div class="metric-card green">
        <h3>Veículos Envolvidos</h3><h1>{dff["veiculos"].sum():,}</h1></div>""", unsafe_allow_html=True)

st.markdown("---")

# ── Linha 1: Evolução mensal + Acidentes por estado ──────────────────────────
col1, col2 = st.columns([3, 2])

with col1:
    st.subheader("📈 Evolução Mensal de Acidentes")
    mes_df = dff.groupby("mes").agg(
        acidentes=("mortos", "count"),
        mortos=("mortos", "sum")
    ).reset_index()
    mes_nomes = {1:"Jan",2:"Fev",3:"Mar",4:"Abr",5:"Mai",6:"Jun",
                 7:"Jul",8:"Ago",9:"Set",10:"Out",11:"Nov",12:"Dez"}
    mes_df["mes_nome"] = mes_df["mes"].map(mes_nomes)

    fig = go.Figure()
    fig.add_trace(go.Bar(x=mes_df["mes_nome"], y=mes_df["acidentes"],
                         name="Acidentes", marker_color="#4b8bff"))
    fig.add_trace(go.Scatter(x=mes_df["mes_nome"], y=mes_df["mortos"],
                             name="Óbitos", mode="lines+markers",
                             line=dict(color="#ff4b4b", width=2)))
    fig.update_layout(template="plotly_dark", legend=dict(orientation="h"),
                      margin=dict(t=10, b=0), height=300)
    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.subheader("🗺️ Acidentes por Estado")
    est_df = dff.groupby("estado").size().reset_index(name="total").sort_values("total", ascending=True)
    fig2 = px.bar(est_df, x="total", y="estado", orientation="h",
                  color="total", color_continuous_scale="Blues",
                  template="plotly_dark")
    fig2.update_layout(margin=dict(t=10, b=0), height=300,
                       coloraxis_showscale=False, yaxis_title="")
    st.plotly_chart(fig2, use_container_width=True)

# ── Linha 2: Causas + Tipo + Condição meteorológica ──────────────────────────
col3, col4, col5 = st.columns(3)

with col3:
    st.subheader("⚠️ Principais Causas")
    causa_df = dff["causa"].value_counts().reset_index()
    causa_df.columns = ["causa", "total"]
    fig3 = px.pie(causa_df, values="total", names="causa",
                  hole=0.45, template="plotly_dark",
                  color_discrete_sequence=px.colors.sequential.Blues_r)
    fig3.update_layout(margin=dict(t=10, b=0), height=300,
                       legend=dict(font=dict(size=10)))
    st.plotly_chart(fig3, use_container_width=True)

with col4:
    st.subheader("🚗 Tipo de Acidente")
    tipo_df = dff["tipo_acidente"].value_counts().reset_index()
    tipo_df.columns = ["tipo", "total"]
    fig4 = px.bar(tipo_df, x="total", y="tipo", orientation="h",
                  color="total", color_continuous_scale="Reds",
                  template="plotly_dark")
    fig4.update_layout(margin=dict(t=10, b=0), height=300,
                       coloraxis_showscale=False, yaxis_title="")
    st.plotly_chart(fig4, use_container_width=True)

with col5:
    st.subheader("🌦️ Condição Meteorológica")
    cond_df = dff["condicao_meteo"].value_counts().reset_index()
    cond_df.columns = ["condicao", "total"]
    fig5 = px.pie(cond_df, values="total", names="condicao",
                  hole=0.45, template="plotly_dark",
                  color_discrete_sequence=px.colors.sequential.Teal)
    fig5.update_layout(margin=dict(t=10, b=0), height=300,
                       legend=dict(font=dict(size=10)))
    st.plotly_chart(fig5, use_container_width=True)

# ── Linha 3: Heatmap dia × período ───────────────────────────────────────────
st.markdown("---")
st.subheader("🗓️ Heatmap — Acidentes por Dia da Semana × Período")

ordem_dias = ['Segunda','Terça','Quarta','Quinta','Sexta','Sábado','Domingo']
ordem_per  = ['Madrugada','Manhã','Tarde','Noite']

heat_df = dff.groupby(["dia_semana","periodo"]).size().reset_index(name="total")
heat_pivot = heat_df.pivot(index="periodo", columns="dia_semana", values="total").reindex(
    index=ordem_per, columns=ordem_dias
).fillna(0)

fig6 = px.imshow(heat_pivot, color_continuous_scale="Blues",
                 template="plotly_dark", aspect="auto",
                 text_auto=True)
fig6.update_layout(margin=dict(t=10, b=0), height=260)
st.plotly_chart(fig6, use_container_width=True)

# ── Linha 4: Top BRs + Tabela ─────────────────────────────────────────────────
col6, col7 = st.columns([2, 3])

with col6:
    st.subheader("🛣️ Rodovias Mais Perigosas")
    br_df = dff.groupby("br").agg(
        acidentes=("mortos","count"), mortos=("mortos","sum")
    ).reset_index().sort_values("acidentes", ascending=False).head(8)
    br_df["br"] = "BR-" + br_df["br"].astype(str)
    fig7 = px.bar(br_df, x="br", y="acidentes", color="mortos",
                  color_continuous_scale="Oranges", template="plotly_dark")
    fig7.update_layout(margin=dict(t=10, b=0), height=280,
                       xaxis_title="", coloraxis_colorbar=dict(title="Óbitos"))
    st.plotly_chart(fig7, use_container_width=True)

with col7:
    st.subheader("📋 Amostra dos Dados")
    colunas = ["data","estado","br","causa","tipo_acidente","mortos","feridos_graves","periodo"]
    st.dataframe(
        dff[colunas].sort_values("mortos", ascending=False).head(15),
        use_container_width=True, height=280
    )

st.markdown("---")
st.caption("Dashboard desenvolvido por Giovanni | Dados simulados com base no padrão PRF | Python · Streamlit · Plotly · Pandas")
