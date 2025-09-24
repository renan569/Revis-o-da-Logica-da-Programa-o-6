# --- Sistema de Login ---

# Definindo credenciais corretas
usuario_correto = "admin"
senha_correta = "1234"

tentativas_max = 3  # número máximo de tentativas

print("🔐 Sistema de Login")
print("----------------------")

for tentativa in range(1, tentativas_max + 1):
    usuario = input("Usuário: ")
    senha = input("Senha: ")

    if usuario == usuario_correto and senha == senha_correta:
        print("\n✅ Bem-vindo(a), acesso liberado!")
        break
    else:
        # Calcula tentativas restantes
        restantes = tentativas_max - tentativa
        if restantes > 0:
            print(f"❌ Credenciais incorretas. Você ainda tem {restantes} tentativa(s).\n")
else:
    # Este bloco else executa se o for terminar sem "break" (todas as tentativas falharam)
    for _ in range(3):
        print("🚫 Acesso bloqueado!")
