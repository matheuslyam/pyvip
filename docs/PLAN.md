# Plano de Ação: Limpeza de Dados na Troca de Conta de Anúncios

## Objetivo
Atender à solicitação de limpar os dados de `MarketingMetric` antigos de uma plataforma quando o `ad_account_id` é alterado no momento de conexão de uma nova conta de anúncios.

## Alterações Necessárias

1.  **Arquivo:** `services/analytics_service.py`
    *   **Método:** `create_or_update_integration`
    *   **Lógica a implementar:** 
        Quando a integração já existir (`else`), antes de sobrescrever o `integration.ad_account_id`, verificar se o novo `ad_account_id` é diferente do atual.
        Se for diferente, disparar um `.delete()` em todas as entradas na tabela `MarketingMetric` para aquele `tenant_id` e `platform`. 
        Isso garantirá que as métricas antigas (da conta antiga) sejam excluídas, preparando a base para a entrada fresca de dados pela função de sincronização.

## Exemplo do Código a ser Inserido
```python
        else:
            # NOVO: Limpar dados se a conta de anúncio mudar
            if integration.ad_account_id != ad_account_id:
                self.db.query(MarketingMetric).filter(
                    MarketingMetric.tenant_id == tenant_id,
                    MarketingMetric.platform == platform
                ).delete(synchronize_session=False)

            integration.ad_account_id = ad_account_id
            integration.access_token = encrypted_token
```

## Próximos Passos (Fase 2 - Pós Aprovação)
-   `backend-specialist`: Vai implementar essa lógica exata no `analytics_service.py`.
-   `database-architect`: Repassará o código para garantir a segurança da exclusão sem risco aos demais tenants e transações (acid).
-   `test-engineer`: Verificará via `test_runner` e/ou `lint_runner` se não quebramos a sanidade.
