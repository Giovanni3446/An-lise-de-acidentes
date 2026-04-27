# Dashboard PRF — Acidentes em Rodovias Federais (2023)

Dashboard interativo para análise de acidentes em rodovias federais brasileiras, desenvolvido com **Python, Streamlit e Plotly**.

![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-1.32+-red?logo=streamlit)
![Plotly](https://img.shields.io/badge/Plotly-5.18+-lightblue?logo=plotly)

---

## 📊 Sobre o Projeto

Este projeto simula e visualiza dados no formato dos registros oficiais da Polícia Rodoviária Federal (PRF), disponíveis em [dados.gov.br](https://www.gov.br/prf/pt-br/acesso-a-informacao/dados-abertos/dados-abertos-da-prf).

O objetivo é demonstrar habilidades em:

- **Análise Exploratória de Dados (EDA)**
- **Construção de dashboards interativos** com filtros dinâmicos
- **Visualização de dados** com Plotly
- **Manipulação de dados** com Pandas

---

## Funcionalidades

- ✅ Filtros dinâmicos por estado, período do dia e mês
- ✅ KPIs em tempo real (acidentes, óbitos, feridos, veículos)
- ✅ Evolução mensal com gráfico de barras + linha de óbitos
- ✅ Distribuição por estado, causa, tipo de acidente e condição meteorológica
- ✅ Heatmap: dia da semana × período do dia
- ✅ Ranking das rodovias mais perigosas

---

## Como rodar localmente

```bash
# 1. Clone o repositório
git clone https://github.com/Giovanni3446/prf-dashboard.git
cd prf-dashboard

# 2. Instale as dependências
pip install -r requirements.txt

# 3. Gere o dataset
python gerar_dados.py

# 4. Rode o dashboard
streamlit run app.py
```

---

## Deploy online (grátis)

1. Acesse [share.streamlit.io](https://share.streamlit.io)
3. Conecte o repositório e defina `app.py` como entry point
4. Clique em **Deploy** — pronto, o link é público!

---

## Estrutura do projeto

```
prf-dashboard/
│
├── app.py               # Dashboard principal (Streamlit)
├── gerar_dados.py       # Script de geração do dataset simulado
├── acidentes_prf_2023.csv  # Dataset gerado
└── README.md
```

---

## 🛠️ Tecnologias

| Ferramenta   | Uso                                  |
| ------------ | ------------------------------------ |
| Python 3.10+ | Linguagem principal                  |
| Pandas       | Manipulação e agregação de dados |
| Plotly       | Gráficos interativos                |
| Streamlit    | Interface web do dashboard           |
| NumPy        | Geração dos dados simulados        |

---

## 📈 Próximos passos

- [X] Integrar com dados reais da PRF via API
- [X] Adicionar mapa geográfico por BR/estado
- [X] Análise preditiva de acidentes com Machine Learning

---

Desenvolvido por **Giovanni** | [LinkedIn](https://linkedin.com/in/) | [GitHub](https://github.com/Giovanni3446)
