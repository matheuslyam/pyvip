## MODIFIED Requirements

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

#### Scenario: Creative Lab Terms
- **When** displaying Creative Lab data
- **Then** "Spend" MUST be displayed as "Investimento" or "Invest."
- **And** "Image" MUST be displayed as "Imagem"
- **And** "Video" MUST be displayed as "Vídeo"

## ADDED Requirements

### Requirement: Creative Name Cleaning
Technical file prefixes and separators MUST be removed for display.

#### Scenario: Displaying Creative Names
- **Given** a creative name like "Vid_Depoimento_Cliente"
- **When** displayed in the UI or Charts
- **Then** it MUST be formatted as "Depoimento Cliente"
- **And** prefixes "Img_" and "Vid_" MUST be removed
- **And** underscores MUST be replaced by spaces
