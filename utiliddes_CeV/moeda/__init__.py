def aumentar(preco = 0, taxa = 0, formato = False):
    res = preco + (preco * taxa / 100)
    return res if not formato else moeda(res)


def diminuir(preco = 0, taxa = 0, formato = False):
    res = preco - (preco * taxa / 100)
    return res if not formato else moeda(res)


def dobro(preco = 0, formato = False):
    res = preco * 2
    return res if not formato else moeda(res)


def metade(preco = 0, formato = False):
    res = preco / 2
    return res if not formato else moeda(res)


def moeda(preco = 0, moeda = 'R$'):
    return f'{moeda} {preco:.2f}'.replace('.', ',')


def resumo(preco = 0, taxa_mais = 10, taxa_menos = 5):
    print('-' * 34)
    print('RESUMO DO VALOR'.center(34))
    print('-' * 34)
    print(f'Preço analisado: \t{moeda(preco)}')
    print(f'O dobro do preço: \t{dobro(preco, True)}')
    print(f'A metade do preço: \t{metade(preco, True)}')
    print(f'Com {taxa_mais}% de aumento: \t{aumentar(preco, taxa_mais, True)}')
    print(f'Com {taxa_menos}% de desconto: \t{diminuir(preco, taxa_menos, True)}')
    print('-' * 34)