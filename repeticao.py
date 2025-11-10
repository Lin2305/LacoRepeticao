import random
palavras = ['Borracha', 'Prego', 'Pneu', 'Martelo']

palavra_secreta = random.choice(palavras).upper()
letras_acertadas = ''
tentativas = 0

while True:

    tentativas += 1
    print('Tentativas: {}'.format(tentativas))
    letra = input('Digite uma letra: ').upper()

    if len(letra) > 1:
        print('Uma letra só pilantra! ')
        continue

    if  letra in palavra_secreta:
        letras_acertadas += letra
    palavra_formada = ''

    for letras_secreta in palavra_secreta:
        if letras_secreta in letras_acertadas:
            palavra_formada += letras_secreta
        else:
            palavra_formada += '*'

    print('Palavra formada: {}'.format(palavra_formada))

    if palavra_formada == palavra_secreta:
        print('Palavra secreta acertada!')
        print('A palavra era: ', palavra_secreta)
        print('Você teve {} tentativas!'.format(tentativas))
        break
