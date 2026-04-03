import os
import calendar
from datetime import datetime

# Ano que deseja criar
ano = datetime.now().year

# Pasta principal
pasta_principal = str(ano)

# Criar pasta do ano
os.makedirs(pasta_principal, exist_ok=True)

meses = [
    "01-Janeiro",
    "02-Fevereiro",
    "03-Março",
    "04-Abril",
    "05-Maio",
    "06-Junho",
    "07-Julho",
    "08-Agosto",
    "09-Setembro",
    "10-Outubro",
    "11-Novembro",
    "12-Dezembro"
]

for i, mes in enumerate(meses, start=1):
    caminho_mes = os.path.join(pasta_principal, mes)
    os.makedirs(caminho_mes, exist_ok=True)

    # Quantidade de dias do mês
    dias = calendar.monthrange(ano, i)[1]

    for dia in range(1, dias + 1):
        pasta_dia = os.path.join(caminho_mes, f"{dia:02d}")
        os.makedirs(pasta_dia, exist_ok=True)

print("Pastas criadas com sucesso!")
