import os
import yaml
from pathlib import Path

class ConfigManager:
    _instance = None
    _config = None
    _tenant_id = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(ConfigManager, cls).__new__(cls)
            cls._instance._load_config()
        return cls._instance

    def _load_config(self):
        """Carrega a configuração do tenant ativo."""
        # 1. Identificar Tenant
        self._tenant_id = os.getenv("TENANT_ID", "default")
        
        # 2. Ler arquivo YAML
        config_path = Path(__file__).resolve().parent.parent / "config" / "tenants.yaml"
        
        try:
            with open(config_path, "r", encoding="utf-8") as f:
                all_configs = yaml.safe_load(f)
        except FileNotFoundError:
            # Fallback seguro se arquivo nÃ£o existir (dev mode)
            all_configs = {}
            print(f"Warning: Config file not found at {config_path}")

        # 3. Selecionar bloco do Tenant
        if self._tenant_id in all_configs:
            self._config = all_configs[self._tenant_id]
        else:
            # Fallback para default se tenant_id nÃ£o existir
            print(f"Warning: Tenant ID '{self._tenant_id}' not found. Using 'default'.")
            self._config = all_configs.get("default", {})

    @property
    def config(self):
        return self._config

    @property
    def tenant_id(self):
        return self._tenant_id

    # Helpers para acesso rÃ¡pido
    @property
    def primary_color(self):
        return self._config.get("primary_color", "#FF4B4B")

    @property
    def secondary_color(self):
        return self._config.get("secondary_color", "#262730")
        
    @property
    def background_color(self):
        return self._config.get("background_color", "#0E1117")

    @property
    def display_name(self):
        return self._config.get("display_name", "Dashboard")
        
    @property
    def logo_url(self):
        return self._config.get("logo_url", "")
