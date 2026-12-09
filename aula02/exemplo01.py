import pandas as pd 

df_vendas = pd.read_excel('./aula02/vendas_eletronicos.xlsx')
print(df_vendas.head(10))

print(df_vendas[['Produto', 'Faturamento Total (R$)']])

print('\n\nTotal de faturamento:')
print(f'Total: R$ {df_vendas['Faturamento Total (R$)'].sum()}')

print('\n\nMaior valor de faturamento:')
print(f'Valor: R$ {df_vendas['Faturamento Total (R$)'].max()}')

print('\n\nMenor valor de faturamento:')
print(f'Valor: R$ {df_vendas['Faturamento Total (R$)'].min()}')

print('\n\nMédia do faturamento:')
print(f'Valor: R$ {round(df_vendas['Faturamento Total (R$)'].mean(), 2)}')

print('\n\nProdutos com nível de satisfação alto')
print(df_vendas[df_vendas['Satisfacao'] == "ALTO"])