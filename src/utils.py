import numpy as np

# Função para filtrar apartamentos com base em critérios específicos
def filter_apartments(df):
    filter1 = (df['Tipo'] == 'Apartamento') & (df['Quartos'] == 1) & (df['Valor'] < 1200)
    filter2 = (df['Tipo'] == 'Apartamento') & (df['Quartos'] >= 2) & (df['Valor'] < 3000) & (df['Area'] >= 70)

    return df[filter1 | filter2].copy()

# Função para criar descrições detalhadas dos imóveis
def describe_dataframe(df):
    vagas_garagem = np.where(
        df['Vagas'] > 0,
        'garagem com ' + df['Vagas'].astype(str) + ' vagas', 
        'sem vaga de garagem'
    )

    quartos = np.where(
        df['Quartos'] > 1, 
        df['Quartos'].astype(str) + ' quartos', 
        df['Quartos'].astype(str) + ' quarto'
    )

    descricao_residencial = (
        df['Tipo'] + ' - ' + df['Bairro'] + ' - ' + 
        quartos + ' - ' + vagas_garagem + 
        ' - Suíte: ' + df['Possui_suite']
    )

    descricao_comercial = (
        df['Tipo'] + ' - ' + 
        df['Bairro'] + ' - ' + 
        vagas_garagem
    )

    df['Descricao'] = np.where(
        df['Quartos'] > 0,
        descricao_residencial,
        descricao_comercial
    )

    return df
