import arquivo

def adicionar_contato(contatos):
    print("\n--- Adicionar Novo Contato ---")
    nome = input("Nome: ").strip()
    telefone = input("Telefone: ").strip()
    email = input("E-mail: ").strip()
    
    if not nome or not telefone:
        print("Erro: Nome e Telefone são campos obrigatórios!")
        return
        
    novo_contato = {"nome": nome, "telefone": telefone, "email": email}
    contatos.append(novo_contato)
    arquivo.salvar_dados(contatos)
    print(f"Contato '{nome}' adicionado com sucesso e salvo!")

def listar_contatos(contatos):
    print("\n--- Lista de Contatos ---")
    if not contatos:
        print("Nenhum contato cadastrado.")
        return
        
    for i, contato in enumerate(contatos, start=1):
        print(f"{i}. Nome: {contato['nome']} | Tel: {contato['telefone']} | Email: {contato['email']}")

def buscar_contato(contatos):
    print("\n--- Buscar Contato ---")
    termo = input("Digite o nome ou parte dele para buscar: ").lower()
    encontrados = [c for c in contatos if termo in c['nome'].lower()]
    
    if not encontrados:
        print("Nenhum contato encontrado com esse termo.")
        return
        
    print(f"\nResultados encontrados ({len(encontrados)}):")
    for contato in encontrados:
        print(f"- Nome: {contato['nome']} | Tel: {contato['telefone']} | Email: {contato['email']}")

def remover_contato(contatos):
    print("\n--- Remover Contato ---")
    nome_remover = input("Digite o nome exato do contato que deseja remover: ").strip()
    
    for contato in contatos:
        if contato['nome'].lower() == nome_remover.lower():
            contatos.remove(contato)
            arquivo.salvar_dados(contatos)
            print(f"Contato '{contato['nome']}' removido e alterações salvas!")
            return
            
    print("Contato não encontrado.")

def atualizar_contato(contatos):
    print("\n--- Atualizar Contato ---")
    nome_atualizar = input("Digite o nome do contato que deseja atualizar: ").strip()
    
    for contato in contatos:
        if contato['nome'].lower() == nome_atualizar.lower():
            print(f"\nContato encontrado: {contato['nome']}")
            print("Deixe em branco caso não queira alterar o campo.")
            
            novo_nome = input(f"Novo Nome [{contato['nome']}]: ").strip()
            novo_tel = input(f"Novo Telefone [{contato['telefone']}]: ").strip()
            novo_email = input(f"Novo Email [{contato['email']}]: ").strip()
            
            if novo_nome: contato['nome'] = novo_nome
            if novo_tel: contato['telefone'] = novo_tel
            if novo_email: contato['email'] = novo_email
            
            arquivo.salvar_dados(contatos)
            print("Contato atualizado com sucesso e alterações salvas!")
            return
            
    print("Contato não encontrado.")