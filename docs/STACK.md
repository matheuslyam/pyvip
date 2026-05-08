# 📦 Stack Técnico Completo - PyVIP

Documentação detalhada de toda a stack tecnológica do projeto, incluindo linguagens, frameworks, bibliotecas, infraestrutura e integrações.

---

## 1. 🔧 Linguagem & Runtime

| Componente | Versão | Uso |
|-----------|--------|-----|
| **Python** | 3.10 | Runtime para backend e aplicação Streamlit |
| **Pip** | Padrão Python 3.10 | Gerenciador de pacotes |
| **Ruff** | Latest | Linter e formatador de código Python |

---

## 2. 🎨 Front-End & Frameworks Web

### Framework Principal
- **Streamlit**: Latest (via requirements.txt)
  - Web UI framework para dashboards interativos
  - Server port: 8501
  - Server address: 0.0.0.0 (aceita conexões externas)
  - Modo: Desenvolvimento e Produção

### Componentes de UI
- **streamlit-option-menu**: Menu de navegação interativo
- **Theme Customizado**: Configurado em `.streamlit/config.toml`
  - Cor primária: `#A855F7` (Roxo)
  - Background: `#0B0E14` (Cinza-escuro)
  - Secondary Background: `#1A1E26` (Cinza-escuro claro)
  - Texto: `#FFFFFF` (Branco)
  - Font: Sans serif

---

## 3. 📊 Análise de Dados & Visualização

### Processamento de Dados
- **Pandas**: Latest (via requirements.txt)
  - Manipulação e transformação de datasets
  - Análise de dados estruturados
  - Integração com Streamlit para exibição

### Cálculos Numéricos
- **NumPy**: Latest (via requirements.txt)
  - Operações matemáticas e arrays
  - Processamento numérico de alta performance
  - Base para operações estatísticas

### Visualização
- **Plotly**: Latest (via requirements.txt)
  - Gráficos interativos (linhas, barras, scatter, etc.)
  - Integração nativa com Streamlit
  - Exportação e análise visual de KPIs

---

## 4. 🗄️ Banco de Dados

### ORM & Acesso a Dados
- **SQLAlchemy**: Latest (via requirements.txt)
  - ORM para abstração de banco de dados
  - Suporte a múltiplos bancos (PostgreSQL, MySQL, SQLite)
  - Queries type-safe e versionadas

### Configuração
- Banco de dados específico: Definido em `.env` (não exposto em código)
- Connection string: Configurável por ambiente
- Migrations: Suportadas via SQLAlchemy

---

## 5. 🔐 Criptografia & Segurança

### Criptografia
- **cryptography**: Latest (via requirements.txt)
  - Criptografia simétrica e assimétrica
  - Hash e signing de dados sensíveis
  - Proteção de credenciais e tokens

### Variáveis de Ambiente
- **python-dotenv**: Latest (via requirements.txt)
  - Carregamento de `.env` para variáveis sensíveis
  - Separação entre desenvolvimento e produção
  - Não commita credenciais no git

---

## 6. 🔌 Integrações Externas

### Meta Ads Integration
- **facebook-business**: Latest (via requirements.txt)
  - SDK oficial do Facebook/Meta
  - Acesso à API de Ads
  - Gerenciamento de campanhas e insights
  - Autenticação via Access Token

### Configuração
- Access Token: Armazenado em `.env`
- API URL: Fornecido pelo SDK do Facebook
- Métodos: Consulta de campanhas, leads, performance, etc.

---

## 7. 📝 Configuração & Serialização

### Configuração YAML
- **PyYAML**: Latest (via requirements.txt)
  - Parsing de arquivos YAML
  - Configuração de settings da aplicação
  - Suporte a estruturas complexas

### Configuração Streamlit
- Arquivo: `.streamlit/config.toml`
- Customização de tema e comportamento
- Configurações per-session

---

## 8. 🧪 Testes & Qualidade

### Linting & Format
- **Ruff**: Configurado via `pyproject.toml`
  - Linting rápido
  - Verificação de código
  - Ignore rules customizadas (E501, F401, etc)

### Execução de Testes
```bash
# Não configurado ainda (framework sugerido: pytest)
```

---

## 9. 🐳 Docker & Containerização

### Dockerfile (Otimizado)

**Stage Único (Production-ready):**

1. **Base**: `python:3.10-slim`
   - Imagem mínima para reduzir tamanho
   - Sem build tools desnecessários

2. **Setup**:
   ```dockerfile
   ENV PYTHONDONTWRITEBYTECODE=1  # Não gera .pyc
   ENV PYTHONUNBUFFERED=1         # Output em tempo real
   WORKDIR /app
   ```

3. **Dependências**:
   ```dockerfile
   COPY requirements.txt .
   RUN pip install --no-cache-dir -r requirements.txt
   ```

4. **Código**:
   ```dockerfile
   COPY . .
   EXPOSE 8501
   ```

5. **Health Check**:
   ```dockerfile
   HEALTHCHECK CMD curl --fail http://localhost:8501/_stcore/health
   ```

6. **Entrypoint**:
   ```dockerfile
   ENTRYPOINT ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
   ```

### Tamanho da Imagem
- Base: python:3.10-slim (~150MB)
- Com dependências: ~300-400MB estimado
- Cache layer: Otimizado com requirements.txt

### Segurança Docker
- Non-root user: Recomendado para implementar
- Health checks: Implementados via curl
- Permissões apropriadas: Em padrão

---

## 10. 🐳 Docker Compose

### docker-compose.yml (Produção)
```yml
Service: pyvip-prod
├── Image: Built via Dockerfile
├── Port: 8501:8501
├── Env: .env (carregado do arquivo)
├── Restart: unless-stopped
└── Environment:
    ├── PYTHONDONTWRITEBYTECODE: 1
    ├── PYTHONUNBUFFERED: 1
    └── (Variáveis do .env)
```

### docker-compose.dev.yml (Desenvolvimento)
```yml
Service: pyvip-dev
├── Image: python:3.10-slim (sem build)
├── Working Dir: /app
├── Port: 8501:8501
├── Volumes:
│   ├── .:/app (código-fonte hot reload)
│   └── pyvip_cache:/root/.streamlit
├── Environment:
│   ├── PYTHONDONTWRITEBYTECODE: 1
│   ├── PYTHONUNBUFFERED: 1
│   └── (Variáveis .env.local)
└── Command: pip install -r requirements.txt && streamlit run app.py
```

---

## 11. 📊 Variáveis de Ambiente

### Arquivo: `.env.example` (referência)

```env
# Database
DATABASE_URL=postgresql://user:password@localhost/pyvip_db

# Meta/Facebook Ads
FACEBOOK_ACCESS_TOKEN=your_facebook_access_token_here
FACEBOOK_AD_ACCOUNT_ID=your_ad_account_id_here

# Application
STREAMLIT_SERVER_PORT=8501
STREAMLIT_SERVER_ADDRESS=0.0.0.0
ENVIRONMENT=development|production

# Logging
DEBUG=false
```

### Variáveis Públicas (Frontend Streamlit)
- Nenhuma necessária (Streamlit roda no backend)

### Variáveis Privadas (Backend)
- `DATABASE_URL`: Conexão com banco de dados
- `FACEBOOK_ACCESS_TOKEN`: Token Meta/Facebook
- `FACEBOOK_AD_ACCOUNT_ID`: ID da conta de anúncios
- Todas as chaves API: Nunca expor ao cliente

---

## 12. 🏗️ Arquitetura de Pastas

```
pyvip/
├── src/ ou app.py              # Código principal (TBD: estrutura)
│
├── components/                 # Componentes Streamlit reutilizáveis
├── pages/                      # Páginas/tabs da aplicação
├── services/                   # Lógica de negócio
│   ├── facebook/              # Integração Facebook Ads
│   ├── database/              # Queries e ORM
│   └── utils/                 # Utilitários gerais
│
├── config/                     # Configurações
│   └── settings.yaml          # Settings da app
│
├── .streamlit/
│   └── config.toml            # Configuração Streamlit
│
├── public/ ou assets/         # Arquivos estáticos (logos, etc)
├── docs/                      # Documentação (incluindo STACK.md)
├── logs/                      # Logs da aplicação
│
├── Dockerfile                 # Build produção
├── docker-compose.yml         # Prod
├── docker-compose.dev.yml     # Dev
│
├── requirements.txt           # Dependências Python
├── .env.example              # Template variáveis
├── pyproject.toml            # Config Ruff e tooling
├── mypy.ini                  # Config tipagem
├── .gitignore                # Files ignorados
└── app.py ou main.py         # Entry point
```

---

## 13. 📱 Responsividade

- **Streamlit Responsivo**: Adapta automaticamente ao tamanho da tela
- **Breakpoints**: Controlados pelo Streamlit
- **Mobile-First**: Suportado nativamente
- **Componentes**: Usar `st.columns()` para layout flexível

---

## 14. 🚀 Pipeline de Deploy

### Local → Produção

```
1. Code Push (Git)
2. Docker Build (Dockerfile)
   ├── pip install requirements.txt
   ├── Copy source code
   └── Health check setup
3. Docker Compose Up
   ├── Container Health Check
   └── Streamlit start (port 8501)
4. Reverse Proxy Configuração (Nginx/Caddy)
5. SSL/TLS (Let's Encrypt - recomendado)
```

---

## 15. 🔐 Segurança & Compliance

### Implementado
- ✅ Non-root user: Recomendado (TBD)
- ✅ HTTPS: Via reverse proxy (recomendado)
- ✅ Variáveis sensíveis via `.env`
- ✅ Criptografia de dados sensíveis
- ✅ Health checks Docker

### Recomendado Implementar
- [ ] Rate limiting (para APIs)
- [ ] CSRF/CORS protection
- [ ] Authentication & Authorization
- [ ] Auditoria de logs
- [ ] 2FA (se necessário)
- [ ] Validação de entrada de dados

---

## 16. 📦 Scripts Disponíveis

```bash
# Desenvolvimento
streamlit run app.py                    # Dev server (port 8501)

# Testing (não configurado)
# python -m pytest                      # Testes (quando implementado)

# Linting
ruff check .                            # Lint código
ruff check --fix .                      # Fix issues

# Docker
docker-compose up -d                    # Start produção
docker-compose -f docker-compose.dev.yml up  # Start desenvolvimento

# Database (quando configurado)
# python init_db.py                     # Initialize DB
```

---

## 17. 🔗 Integrações Externas

### Meta Ads API
- **Método**: REST API via SDK facebook-business
- **Autenticação**: Access Token em `.env`
- **Rate Limiting**: Implementado pelo SDK
- **Dados Suportados**:
  - Campanhas
  - Grupos de anúncios
  - Anúncios
  - Insights e performance
  - Leads e conversões

### Possíveis Integrações Futuras
- Email (SendGrid, AWS SES)
- SMS (Twilio)
- Analytics (Google Analytics)
- CRM (Hubspot, Salesforce)
- Logs centralizados (Sentry, DataDog)
- Cloud Storage (AWS S3, Google Cloud)

---

## 18. 💾 Stack de Produção vs Desenvolvimento

### Produção (docker-compose.yml)
```
image: python:3.10-slim (built)
├── pip install requirements.txt
├── Streamlit server (port 8501)
├── Network: default ou custom
└── Env: .env (arquivo)
```

### Desenvolvimento (docker-compose.dev.yml)
```
image: python:3.10-slim (raw)
├── volumes: .:/app (hot reload)
├── Streamlit dev server (port 8501)
├── Network: pyvip_network
└── Env: .env.local ou inline
```

---

## 19. 🎯 Próximos Passos para Escalabilidade

1. **Caching**: Redis para cache distribuído
2. **Database**: PostgreSQL para produção (SQLite para dev)
3. **Reverse Proxy**: Nginx com load balancing
4. **Monitoring**: Prometheus + Grafana
5. **CI/CD**: GitHub Actions ou GitLab CI
6. **CDN**: Cloudflare para assets estáticos
7. **Logging Centralizado**: ELK Stack ou DataDog
8. **Testing**: pytest framework com cobertura
9. **Authentication**: OAuth2 / JWT (se necessário)

---

## 📝 Notas Importantes

- **Porta Padrão**: 8501 (Streamlit)
- **Hostname**: 0.0.0.0 (aceita conexões externas)
- **Python**: 3.10 slim (otimizado para Docker)
- **Modo Desenvolvimento**: Hot reload via volumes Docker
- **Meta Integration**: Access Token nunca deve estar no código
- **Database**: Configurável via DATABASE_URL no `.env`

---

**Última atualização**: 2026-04-03
**Versão da Stack**: v1.0.0
