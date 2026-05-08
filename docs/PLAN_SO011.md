# Service Order #011 - Facebook API Integration

## Goal
Enable automated Facebook Ads data retrieval using the System User Token provided by the user.
Securely configure the environment and ensure the `AnalyticsService` can access these credentials.

## User Review Required
> [!IMPORTANT]
> **Token Security**: The System User Token will be stored in `d:/coding/projects/pyvip/.env`.
> This file is **local only** and excludes from git.
> A script will be used to inject this token into the `Integration` database table, treating the `.env` as the "Bootstrap Source".

## Proposed Changes

### Phase 1: Environment & Security (DevOps)
1.  **[NEW] `.env`**: Create file with `FB_ACCESS_TOKEN` and `FB_AD_ACCOUNT_ID`.
2.  **[NEW] `.env.example`**: Create template with sanitized values.
3.  **[UPDATE] `.gitignore` & `.dockerignore`**: Ensure `.env` is ignored.

### Phase 2: Backend Integration (Backend)
1.  **[NEW] `scripts/bootstrap_integration.py`**:
    *   Reads `FB_ACCESS_TOKEN` and `FB_AD_ACCOUNT_ID` from environment.
    *   Upserts into the `Integration` table (Platform: Facebook).
    *   This bridges the gap between "Environment" and "Database-driven Service".
2.  **[VERIFY] `services/facebook_service.py`**:
    *   Confirm `fetch_daily_insights` works with the new token.

### Phase 3: Verification (Test Engineer)
1.  **[NEW] `tests/test_fb_connection.py`**:
    *   Simple script to call `FacebookService.get_ad_account_name()` or similar using the DB credential.
    *   Verifies the full chain: `.env` -> `DB` -> `Service` -> `API`.

## Detailed Task List
1.  **DevOps Agent**: Configure `.env`, `.env.example`, `.gitignore`.
2.  **Backend Agent**: Create `scripts/bootstrap_integration.py`.
3.  **Test Agent**: Run `python scripts/bootstrap_integration.py` then `python tests/test_fb_connection.py`.

## Success Criteria
*   `.env` exists and is ignored.
*   Database `Integration` table contains the valid Token.
*   Test script prints "✅ Facebook API Connected: [Account Name]".
