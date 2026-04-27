import pandas as pd
import numpy as np

np.random.seed(42)
n = 5000

estados = ['SP', 'MG', 'RJ', 'PR', 'RS', 'BA', 'SC', 'GO', 'ES', 'MT']
pesos_estados = [0.20, 0.15, 0.12, 0.10, 0.09, 0.08, 0.07, 0.06, 0.07, 0.06]

causas = [
    'Velocidade incompatível', 'Falta de atenção', 'Ultrapassagem indevida',
    'Ingestão de álcool', 'Dormindo', 'Desobediência à sinalização',
    'Animais na pista', 'Defeito mecânico'
]
pesos_causas = [0.25, 0.22, 0.15, 0.12, 0.10, 0.08, 0.05, 0.03]

tipos = ['Colisão frontal', 'Saída de pista', 'Colisão traseira',
         'Atropelamento', 'Capotamento', 'Colisão lateral']
pesos_tipos = [0.22, 0.20, 0.18, 0.15, 0.13, 0.12]

condicoes = ['Céu claro', 'Nublado', 'Chuva', 'Neblina', 'Sol']
pesos_cond = [0.45, 0.25, 0.18, 0.07, 0.05]

df = pd.DataFrame({
    'data': pd.to_datetime(
        np.random.choice(pd.date_range('2023-01-01', '2023-12-31'), n)
    ),
    'estado': np.random.choice(estados, n, p=pesos_estados),
    'causa': np.random.choice(causas, n, p=pesos_causas),
    'tipo_acidente': np.random.choice(tipos, n, p=pesos_tipos),
    'condicao_meteo': np.random.choice(condicoes, n, p=pesos_cond),
    'mortos': np.random.choice([0, 1, 2, 3], n, p=[0.70, 0.18, 0.08, 0.04]),
    'feridos_graves': np.random.choice([0, 1, 2, 3, 4], n, p=[0.50, 0.25, 0.15, 0.07, 0.03]),
    'feridos_leves': np.random.choice([0, 1, 2, 3, 4, 5], n, p=[0.35, 0.30, 0.20, 0.10, 0.03, 0.02]),
    'veiculos': np.random.choice([1, 2, 3, 4], n, p=[0.20, 0.55, 0.18, 0.07]),
    'br': np.random.choice([101, 116, 381, 153, 40, 262, 365, 60], n),
    'dia_semana': np.random.choice(
        ['Segunda','Terça','Quarta','Quinta','Sexta','Sábado','Domingo'], n,
        p=[0.12, 0.12, 0.12, 0.12, 0.14, 0.19, 0.19]
    ),
    'periodo': np.random.choice(['Manhã','Tarde','Noite','Madrugada'], n, p=[0.25,0.30,0.28,0.17]),
})

df['mes'] = df['data'].dt.month
df['mes_nome'] = df['data'].dt.strftime('%b')
df['total_vitimas'] = df['mortos'] + df['feridos_graves'] + df['feridos_leves']
df['fim_de_semana'] = df['dia_semana'].isin(['Sábado','Domingo'])

df.to_csv('acidentes_prf_2023.csv', index=False)
print(f"Dataset gerado: {len(df)} registros")
