import arquivo
import contatos

def exibir_menu():
    print("\n=====================================")
    print("  SISTEMA DE GERENCIAMENTO DE CONTATOS")
    print("=====================================")
    print("1. Adicionar Contato")
    print("2. Listar Contatos")
    print("3. Buscar Contato")
    print("4. Remover Contato")
    print("5. Atualizar Contato")
    print("6. Sair")
    print("=====================================")

def main():

    lista_contatos = arquivo.carregar_dados()
    
    while True:
        exibir_menu()
        opcao = input("Escolha uma das opções abaixo: ").strip()
        
        if opcao == "1":
            contatos.adicionar_contato(lista_contatos)
        elif opcao == "2":
            contatos.listar_contatos(lista_contatos)
        elif opcao == "3":
            contatos.buscar_contato(lista_contatos)
        elif opcao == "4":
            contatos.remover_contato(lista_contatos) 
        elif opcao == "5":
            contatos.atualizar_contato(lista_contatos)
        elif opcao == "6":
            print("\nEncerrando o sistema...!")
            break
        else:
            print("Opção inválida! Tente novamente.")

if __name__ == "__main__":
    main()