## ADDED Requirements

### Requirement: Date Formatting
Dates MUST follow Brazilian standard.

#### Scenario: Table Display
- **Given** a timestamp `2026-01-07 05:18:07`
- **When** displayed in the table
- **Then** it MUST be formatted as `07/01/2026 05:18`

### Requirement: Column Translation
Technical names MUST be replaced by business terms.

#### Scenario: Table Headers
- **When** the table is rendered
- **Then** the headers MUST be:
    - Date -> Data/Hora
    - Revenue -> Receita
    - Orders -> Pedidos
    - Conversion_Rate -> Taxa de Conv.
    - New_Customers -> Novos Clientes
    - Recurring_Customers -> Recorrência
