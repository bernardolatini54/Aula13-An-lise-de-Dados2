import pandas as pd

df_vendas = pd.read_excel('./aula02/vendas_roupas.xlsx')
print(df_vendas)

print('\n\nUnidades vendidas')
print(f'Total: {df_vendas['Unidades Vendidas'].sum()}')

print('\n\nMédia do preço dos produtos:')
print(f'Total: R$ {df_vendas['Preco por Unidade (R$)'].mean()}')

print('\n\nMaior valor de faturamento')
print(f'Valor: R$ {df_vendas['Faturamento Total (R$)'].max()}')

print('\n\nMenor valor de faturamento')
print(f'Valor: R$ {df_vendas['Faturamento Total (R$)'].min()}')

print('\n\nProdutos com avaliações baixas')
print(df_vendas[df_vendas['Satisfacao'] == "BAIXO"])

print('\n\nProdutos cpm faturamento acima da média')
media = df_vendas['Faturamento Total (R$)'].mean()
print(f'Média do faturamento: R$ {df_vendas['Faturamento Total (R$)'].mean()}')
print(df_vendas[df_vendas['Faturamento Total (R$)'] > media])