# Proposal: Sprint 3.2 - Localization & Formatting (PT-BR)

## 1. Goal
Fully localize the dashboard content into Portuguese (PT-BR) and implement Brazilian formatting standards for Currency (Real) and Percentages.

## 2. Context
The UI shell is ready, but the data presentation is inconsistent. Users see English headers ("Revenue") and US number formats ("1,000.00"). We need to standardize this to build trust with the client.

## 3. Execution Strategy
- **Formatter Helpers**: Create `modules/utils.py` file containing robust functions to format numbers into PT-BR strings (`R$ 1.000,00`, `10,5%`).
- **App Refactoring**: Update `app.py` to:
  - Import and use these formatters for all Top-Row KPIs.
  - Rename DataFrame columns before displaying them in tables (e.g., `df.rename(columns={'Revenue': 'Receita'})`).
- **Sidebar Update**: Ensure specific UI elements like the Date Filter label are in PT-BR.

## 4. Outcome
- **KPIs**: Display "R$ 150.000,00" (correct separators).
- **Tables**: Headers are "Receita", "Pedidos", "Taxa Conv.", not "Revenue", "Orders".
- **Language**: No visible English terms in the main interface.
