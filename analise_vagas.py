import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from collections import Counter

# Função para extrair habilidades da descrição
def extrair_habilidades(texto):
    # --- CORREÇÃO AQUI ---
    # Verifica se o texto é uma string antes de processar
    if not isinstance(texto, str):
        return [] # Se não for texto (ex: célula vazia), retorna uma lista vazia
    
    texto = texto.lower()
    habilidades_encontradas = []
    
    # Lista de habilidades que vamos procurar
    lista_habilidades = {
        'python': 'python', 'sql': 'sql', 'power bi': 'power bi', 'tableau': 'tableau',
        'excel': 'excel', 'r': 'r', 'spark': 'spark', 'machine learning': 'machine learning',
        'aws': 'aws', 'azure': 'azure', 'airflow': 'airflow', 'etl': 'etl',
        'tensorflow': 'tensorflow', 'pytorch': 'pytorch', 'scikit-learn': 'scikit-learn'
    }
    
    for nome, token in lista_habilidades.items():
        if token in texto:
            habilidades_encontradas.append(nome)
            
    return habilidades_encontradas

# Carregar o dataset
print("Carregando os dados...")
df = pd.read_csv('vagas_dados.csv')

# 1. Análise de Habilidades
print("Analisando as habilidades mais pedidas...")
df['habilidades'] = df['descricao'].apply(extrair_habilidades)
todas_habilidades = [habilidade for lista in df['habilidades'] for habilidade in lista]
contagem_habilidades = Counter(todas_habilidades)
df_habilidades = pd.DataFrame(contagem_habilidades.items(), columns=['Habilidade', 'Contagem']).sort_values(by='Contagem', ascending=False)

# 2. Análise de Localização
print("Analisando as cidades com mais vagas...")
df_localizacao = df['localizacao'].value_counts().reset_index()
df_localizacao.columns = ['Localização', 'Contagem']

# 3. Análise de Nível de Experiência
print("Analisando a distribuição de senioridade...")
df_nivel = df['nivel'].value_counts().reset_index()
df_nivel.columns = ['Nível', 'Contagem']

# --- GERAÇÃO DOS GRÁFICOS ---
print("Gerando os gráficos...")

# Estilo dos gráficos
sns.set_style("whitegrid")
cor_barra = "#8b101d"
cor_pizza = ["#8b101d", "#d5858e", "#e1cebd"]

# Gráfico 1: Top 10 Habilidades
plt.figure(figsize=(12, 8))
sns.barplot(x='Contagem', y='Habilidade', data=df_habilidades.head(10), palette=[cor_barra])
plt.title('Top 10 Habilidades Mais Pedidas em Vagas de Dados', fontsize=16)
plt.xlabel('Número de Vagas', fontsize=12)
plt.ylabel('Habilidade', fontsize=12)
plt.tight_layout()
plt.savefig('grafico_habilidades.png')
print("Salvo: grafico_habilidades.png")

# Gráfico 2: Top 5 Cidades
plt.figure(figsize=(12, 8))
sns.barplot(x='Contagem', y='Localização', data=df_localizacao.head(5), palette=[cor_barra])
plt.title('Top 5 Cidades com Mais Vagas', fontsize=16)
plt.xlabel('Número de Vagas', fontsize=12)
plt.ylabel('Localização', fontsize=12)
plt.tight_layout()
plt.savefig('grafico_cidades.png')
print("Salvo: grafico_cidades.png")

# Gráfico 3: Distribuição de Nível
plt.figure(figsize=(10, 8))
plt.pie(df_nivel['Contagem'], labels=df_nivel['Nível'], autopct='%1.1f%%', startangle=140, colors=cor_pizza, textprops={'fontsize': 14})
plt.title('Distribuição de Vagas por Nível de Experiência', fontsize=16)
plt.axis('equal') # Garante que o gráfico de pizza seja um círculo
plt.savefig('grafico_niveis.png')
print("Salvo: grafico_niveis.png")

print("\nAnálise concluída! Os gráficos foram salvos na pasta.")