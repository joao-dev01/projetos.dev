import pandas as pd # essa biblioteca pandas permite a interação do meu código com excel
import smtplib                        # importa a biblioteca para enviar emails via SMTP
from email.message import EmailMessage  # importa classe para criar mensagens de email


# importar a base de dados 
tabela_vendas = pd.read_excel(r"C:\Users\João Pedro\Desktop\python.aprendizado\projetos-avançados\Vendas.xlsx") # estou armazenando na variavel tabela_vendas o meu arquivo em excel, para que ele(arq excel) possa ser lido
# essa parte onde tem Users\João Pedro e aonde o arquivo Vendas.xlsx esta localizado

# visualizar essa base de dados
pd.set_option('display.max_columns', None) # isso diz, que nao tem um maximo de colunas, ou seja, qr q no caso o pandas me mostre todas as colunas do excel
print(tabela_vendas)

# faturamento por loja 

# Seleciona apenas as colunas "ID Loja" e "Valor Final",
# agrupa as linhas por "ID Loja" e soma os valores de "Valor Final" para cada loja
faturamento = tabela_vendas[['ID Loja', 'Valor Final']].groupby('ID Loja').sum()
print(faturamento)

# quantidade de produtos vendidos por loja 
quantidade = tabela_vendas[['ID Loja', 'Quantidade']].groupby('ID Loja').sum() # msm logica do codigo acima, so ao inves de ser valor final, troquei para quantidade
print(quantidade)


print('-' * 50)
# ticket medio por produto em cada loja

# Calcula o ticket médio dividindo o faturamento total pelo número de itens vendidos.
# O resultado é transformado em tabela (.to_frame()) e armazenado em 'ticket_medio'.
ticket_medio = (faturamento['Valor Final'] / quantidade['Quantidade']).to_frame() # o to frame e opcional, visualmente nn muda nd, mais ele transforma uma serie dados em uma tabela
print(ticket_medio)



# enviar um email com relatorio

# Email do remetente (sua conta Outlook)
email_remetente = "joaopedrosoaresdaudt.24@gmail.com@outlook.com"  

# Senha do remetente (ou senha de app se usar autenticação de 2 fatores)
senha = "24042007jp@"                        

# Email do destinatário
email_destino = "jpempreendedor72@gmail.com" 
# Cria a mensagem de email
msg = EmailMessage()
msg['Subject'] = "Relatório de Vendas por Loja"  # Assunto do email
msg['From'] = email_remetente                     # Remetente
msg['To'] = email_destino                         # Destinatário


msg.set_content = (f'''                          
Prezados

Segue o Relatório de Vendas por cada Loja.

Faturamento:
{faturamento} 

Quantidade Vendida:
{quantidade}

Ticket medio dos Produtos por cada Loja:
{ticket_medio}

Qualquer dúvida estou a diposição.
''') # quando se começa e termina com tres aspas simples, esta dizendo ao python que tem mais de uma linha e esse codigo e o corpo do email


# Conecta ao servidor SMTP do Outlook
with smtplib.SMTP('smtp.office365.com', 587) as smtp:
    smtp.starttls()               # inicia conexão segura (TLS)
    smtp.login(email_remetente, senha)  # faz login na conta do Outlook
    smtp.send_message(msg)        # envia a mensagem criada

print("Email enviado com sucesso!")  # mensagem no console confirmando envio