import os
import sys

# Adiciona o diretorio raiz ao path para importar modulos
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from modules.config_manager import ConfigManager

def main():
    print("--- Verificacao de Tenant ---")
    
    # Teste 1: Default
    print(f"\n[1] Tenant Atual (ENV: {os.getenv('TENANT_ID')})")
    cm = ConfigManager()
    print(f"    ID: {cm.tenant_id}")
    print(f"    Nome: {cm.display_name}")
    print(f"    Cor Primaria: {cm.primary_color}")
    print(f"    Logo: {cm.logo_url}")

    if cm.tenant_id == "default":
        print("    -> Carregou DEFAULT corretamente (se ENV nao definido).")
    else:
        print(f"    -> Tenant carregado: {cm.tenant_id}")

if __name__ == "__main__":
    main()
