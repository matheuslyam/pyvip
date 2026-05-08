# Spec: Chart Design System - Specifics

## ADDED Requirements

### Requirement: Specific Chart Tweaks
Certain charts MUST include specific overrides.

#### Scenario: Creative Lab Colors
Donut/Scatter maps:
- "Imagem": Cyan (`#00F5FF`)
- "Vídeo": Purple (`#9D50FF`)
- "Desconhecido": Grey (`#333333`)

#### Scenario: Sales Heatmap
Color Scale: Custom continuous scale or `Viridis` (if appropriate), but preferred Custom `[(0, '#141416'), (1, '#D9FF41')]`.
