c=input('Escreva algo: ')

print(type(c))

print('É um número? ',c.isnumeric())
print('É uma palavra? ',c.isalpha())
print('Está somente em maisúculo? ',c.isupper())
print('Está somente em minúsculo?',c.islower())