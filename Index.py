def calcula_maior_livro(l1, l2, l3, l4, l5):
    maior = max(l1, l2, l3, l4, l5)
    return maior


livro1 = int(input("Digite o número de páginas do Livro 1: "))
livro2 = int(input("Digite o número de páginas do Livro 2: "))
livro3 = int(input("Digite o número de páginas do Livro 3: "))
livro4 = int(input("Digite o número de páginas do Livro 4: "))
livro5 = int(input("Digite o número de páginas do Livro 5: "))

maior_pagina = calcula_maior_livro(livro1, livro2, livro3, livro4, livro5)

if maior_pagina == livro1:
    livro = 1
elif maior_pagina == livro2:
    livro = 2
elif maior_pagina == livro3:
    livro = 3
elif maior_pagina == livro4:
    livro = 4
else:
    livro = 5

print(f"O Livro {livro} tem mais páginas, com {maior_pagina} páginas.")
