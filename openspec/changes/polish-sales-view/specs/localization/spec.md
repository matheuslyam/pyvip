## ADDED Requirements

### Requirement: Funnel Localization
Funnel stages MUST be displayed in Portuguese.

#### Scenario: Funnel Stage Names
- **When** the Funnel chart is rendered
- **Then** the stages MUST be translated:
    - "Sessions" -> "Sessões"
    - "Add to Cart" -> "Carrinho"
    - "Checkout" -> "Pagamento"
    - "Purchases" -> "Compras"

### Requirement: Heatmap Localization
Heatmap axes and legends MUST be displayed in Portuguese.

#### Scenario: Heatmap Labels
- **When** the Heatmap chart is rendered
- **Then** the labels MUST be:
    - Y-Axis -> "Dia da Semana"
    - X-Axis -> "Hora"
    - Color Bar -> "Volume de Vendas"
