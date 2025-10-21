import re

with open(file='pagina.txt', mode='r', encoding='utf-8') as fp:
    cpfs = re.findall(pattern="[0-9]{3}\-[0-9]{3}\-[0-9]{3}\-[0-9]{2}", string=fp.read())
    with open(file='csv\cpfs.csv', mode='w', encoding='utf-8') as csv:
        csv.write('CPF\n')
        for cpf in cpfs:
            csv.write(f'{cpf}\n')
    print(f'csv bosta feito ai!')