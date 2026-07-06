import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# BUSCANDO OS DADOS E CRIANDO O FILTROS
try:
    print('Obtendo dados...')
    ENDEREÇO_DADOS = r'https://www.ispdados.rj.gov.br/Arquivos/BaseDPEvolucaoMensalCisp.csv'

    df_tentativa_feminicidio = pd.read_csv(ENDEREÇO_DADOS, sep=';', encoding='latin-1')
    df_tentativa_feminicidio = df_tentativa_feminicidio[['munic', 'tentativa_feminicidio']]
    df_tentativa_feminicidio = df_tentativa_feminicidio.groupby(['munic'], as_index=False)['tentativa_feminicidio'].sum()
    df_tentativa_feminicidio = df_tentativa_feminicidio.sort_values(by='tentativa_feminicidio', ascending=False)

except Exception as e:
    print(f'Erro ao carregar dados: {e}')

# CALCULANDO MEDIDAS
try:
    array_tentativa_feminicidio = np.array(df_tentativa_feminicidio['tentativa_feminicidio'])

    media = np.mean(array_tentativa_feminicidio)
    mediana = np.median(array_tentativa_feminicidio)
    distancia = abs((media - mediana) / mediana)
   
    q1 = np.quantile(array_tentativa_feminicidio, 0.25)
    q3 = np.quantile(array_tentativa_feminicidio, 0.75)
    maximo = np.max(array_tentativa_feminicidio)
    minimo = np.min(array_tentativa_feminicidio)
    amplitude = maximo - minimo
    iqr = q3 - q1
    limite_inferior = q1 - (1.5 * iqr)
    limite_superior = q3 + (1.5 * iqr)
    variancia = np.var(array_tentativa_feminicidio)
    distancia_variancia = variancia / (media ** 2)
    desvio_padrao = np.std(array_tentativa_feminicidio)
    coef_variacao = desvio_padrao / media

    assimetria = df_tentativa_feminicidio['tentativa_feminicidio'].skew()
    curtose = df_tentativa_feminicidio['tentativa_feminicidio'].kurtosis()

    df_menores_feminicidios = df_tentativa_feminicidio[df_tentativa_feminicidio['tentativa_feminicidio'] <= q1]
    df_maiores_feminicidios = df_tentativa_feminicidio[df_tentativa_feminicidio['tentativa_feminicidio'] >= q3]

except Exception as e:
    print(f'Erro ao calcular medidas: {e}')

# MOSTRANDO MEDIDAS
try:
    print("\nMedidas - KPI")
    print(f'Média: {media:.0f}')
    print(f'Mediana: {mediana:.0f}')
    print(f'Distância: {distancia:.0%}')
   

    print('\nQuartis')
    print(f'Q1 = {q1:.0f}')
    print(f'Q2 ou Mediana = {mediana:.0f}')
    print(f'Q3 = {q3:.0f}')


    print(f'\nMunicípios com Menos Tentativas de Feminicídio')
    print(df_menores_feminicidios.sort_values(by='tentativa_feminicidio', ascending=True).head(10).to_string(index=False))

    print(f'\nMunicípios com Mais Tentativas de Feminicídio')
    print(df_maiores_feminicidios.sort_values(by='tentativa_feminicidio', ascending=False).head(10).to_string(index=False))

except Exception as e:
    print(f'Erro ao demonstrar quartis: {e}')

try:
    print('\nMedidas de Dispersão')
    print(f'Maior Valor: {maximo}')
    print(f'Menor Valor: {minimo}')
    print(f'Amplitude Total: {amplitude}')

except Exception as e:
    print(f'Erro ao demonstrar medidas de dispersão: {e}')

try:
    
    df_outliers_superior = df_tentativa_feminicidio.loc[df_tentativa_feminicidio['tentativa_feminicidio'] > limite_superior]
    df_outliers_inferior = df_tentativa_feminicidio.loc[df_tentativa_feminicidio['tentativa_feminicidio'] < limite_inferior]

    print(f'\nCalculando Outliers')
    print(f'IQR: {iqr:.0f}')
    print(f'Limite Inferior: {limite_inferior:.0f}')
    print(f'Limite Superior: {limite_superior:.0f}')

    if len(df_outliers_inferior) == 0:
        print('Não há Outliers Inferiores')
    else:
        print(df_outliers_inferior.sort_values(by='tentativa_feminicidio', ascending=False).head(10).to_string(index=False))

    if len(df_outliers_superior) == 0:
        print('Não existem Outliers Superiores')
    else:
        print(df_outliers_superior.sort_values(by='tentativa_feminicidio', ascending=False).head(10).to_string(index=False))

except Exception as e:
    print(f'Erro ao calcular Outliers {e}')

try:
    print(f'\nCálculo da Assimetria')
    print(f'Assimetria: {assimetria:.2f}')

except Exception as e:
    print(f'Erro ao demonstrar assimetria: {e}')

try:
    print(f'\nCálculo da Curtose')
    print(f'Curtose: {curtose:.2f}')

except Exception as e:
    print(f'Erro ao demonstrar curtose: {e}')

try:
    print(f'\nCálculo de Variabilidade')
    print(f'Variância: {variancia:.0f}')
    print(f'Distância entre a Média e a Variância: {distancia_variancia:.0%}')
    print(f'Desvio Padrão: {desvio_padrao:.0f}')
    print(f'Coeficiente de Variação: {coef_variacao:.0%}\n')

except Exception as e:
    print(f'Erro ao demonstrar variabilidade: {e}')

print('Análises Gerais')
print('''
    A média de tentativas de feminicídio por município é 6, mas a mediana é só 2 — sinal de distribuição bem desigual.
    25% dos municípios não tiveram nenhum caso; 75% tiveram 6 ou menos.
    Só um grupo pequeno de municípios grandes puxa os números pra cima.
    Rio de Janeiro lidera isolado com 186 casos, seguido de Duque de Caxias (31) e Nova Iguaçu/Campos dos Goytacazes (29).
    A maioria das cidades pequenas (Duas Barras, Cambuci, etc.) registrou zero casos.
    O limite de outlier (IQR) ficou em 15 — todos os 5 maiores municípios são estatisticamente atípicos.
    Assimetria de 8,15 e curtose de 72,30 confirmam uma distribuição extremamente concentrada e com cauda longa.
    O desvio padrão (20) é maior que a própria média, e o Coeficiente de Variação (322%) mostra dispersão altíssima.
    O histograma reforça isso: 79 municípios ficam na faixa de 0–9 casos, e só o Rio de Janeiro ocupa a faixa mais extrema (177–186).
    Conclusão: o fenômeno é fortemente concentrado em poucos centros urbanos — o próximo passo ideal é normalizar por população
    (taxa por 100 mil habitantes) pra saber se isso reflete gravidade real ou só efeito do tamanho da cidade.
''')

# GRÁFICOS
try:
    fig, axes = plt.subplots(2, 2, figsize=(16, 10), constrained_layout=True)

    # Posição 1 - BoxPlot
    axes[0, 0].boxplot(array_tentativa_feminicidio, vert=False, showmeans=True)
    axes[0, 0].set_title('BoxPlot - Tentativa de Feminicídio')
    axes[0, 0].set_yticks([])

    # Posição 2 - Resumo Estatístico
    tr = axes[0, 1].transAxes
    axes[0, 1].text(0.05, 0.92, f'Média: {media:.0f}', fontsize=11, transform=tr)
    axes[0, 1].text(0.05, 0.82, f'Distância: {distancia:.0%}' if distancia is not None else 'Distância: N/A', fontsize=11, transform=tr)
    axes[0, 1].text(0.05, 0.72, f'Limite Inferior: {limite_inferior:.0f}', fontsize=11, color='red', transform=tr)
    axes[0, 1].text(0.05, 0.62, f'Mínimo: {minimo:.0f}', fontsize=11, transform=tr)
    axes[0, 1].text(0.05, 0.52, f'Q1: {q1:.0f}', fontsize=11, transform=tr)
    axes[0, 1].text(0.05, 0.42, f'Mediana: {mediana:.0f}', fontsize=11, transform=tr)
    axes[0, 1].text(0.05, 0.32, f'Q3: {q3:.0f}', fontsize=11, transform=tr)
    axes[0, 1].text(0.05, 0.22, f'Limite Superior: {limite_superior:.0f}', fontsize=11, transform=tr)
    axes[0, 1].text(0.05, 0.12, f'Máximo: {maximo:.0f}', fontsize=11, transform=tr)
    axes[0, 1].text(0.05, 0.02, f'Amplitude Total: {amplitude:.0f}', fontsize=11, transform=tr)
    axes[0, 1].text(0.52, 0.92, f'Assimetria: {assimetria:.2f}', fontsize=11, transform=tr)
    axes[0, 1].text(0.52, 0.82, f'Curtose: {curtose:.2f}', fontsize=11, transform=tr)
    axes[0, 1].text(0.52, 0.72, f'Variância: {variancia:.0f}', fontsize=11, transform=tr)
    axes[0, 1].text(0.52, 0.62, f'Dist. Variância: {distancia_variancia:.0%}', fontsize=11, transform=tr)
    axes[0, 1].text(0.52, 0.52, f'Desvio Padrão: {desvio_padrao:.0f}', fontsize=11, transform=tr)
    axes[0, 1].text(0.52, 0.42, f'Coef. Variação: {coef_variacao:.0%}', fontsize=11, transform=tr)
    axes[0, 1].axis('off')
    axes[0, 1].set_title('Resumo Estatístico')

    # Posição 3 - Outliers Superiores
    if len(df_outliers_superior) > 0:
        df_plot_outliers = df_outliers_superior.sort_values(by='tentativa_feminicidio', ascending=True).copy()
        bars = axes[1, 0].barh(df_plot_outliers['munic'], df_plot_outliers['tentativa_feminicidio'], color='tomato')
        axes[1, 0].bar_label(bars, fmt='%.0f', padding=5, fontsize=8)
        axes[1, 0].set_xlim(0, df_plot_outliers['tentativa_feminicidio'].max() * 1.18)
        axes[1, 0].set_title('Municípios com Outliers Superiores')
    else:
        axes[1, 0].text(0.5, 0.5, 'Sem outliers superiores', ha='center', va='center', transform=axes[1, 0].transAxes)
        axes[1, 0].axis('off')

    # Posição 4 - Histograma
    axes[1, 1].hist(array_tentativa_feminicidio, bins=20, color='steelblue', edgecolor='white')
    axes[1, 1].axvline(media, color='green', linewidth=1.5, label='Média')
    axes[1, 1].axvline(mediana, color='orange', linewidth=1.5, label='Mediana')
    axes[1, 1].set_title('Histograma - Tentativa de Feminicídio')
    axes[1, 1].legend()

    contagens, limites = np.histogram(array_tentativa_feminicidio, bins=20)
    print('\nFaixas do Histograma')
    for i in range(len(contagens)):
        if contagens[i] > 0:
            print(f'Faixa {i+1} - {limites[i]:.0f} até {limites[i+1]:.0f} => {contagens[i]} municípios')

    plt.show()

except Exception as e:
    print(f'Erro ao gerar gráficos: {e}')