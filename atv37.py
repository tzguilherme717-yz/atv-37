# Validação de CPF Simples
# Peça ao usuário para digitar um CPF (apenas números). Se ele tiver exatamente 11 dígitos, exiba “CPF válido.”
#  Caso contrário, exiba “CPF inválido.”

cpf = input("digite o CPF : ")

# Explicação sobre len():
# len(objeto) retorna o número de elementos em 'objeto' (por exemplo, o número de caracteres em uma string
# ou o número de itens em uma lista). No contexto abaixo, len(cpf) obtém quantos caracteres o CPF possui.
# Objetivo: garantir que o CPF tenha exatamente 11 caracteres/dígitos antes de considerá-lo válido.

if cpf and len(cpf) == 11:
    print("CPF válido.")
else:
    print("CPF inválido.")