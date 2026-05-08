# Spec: The Drawing G

## ADDED Requirements

### Requirement: Loader Override
The system MUST hide the default Streamlit loading indicator.

#### Scenario: CSS Injection
Target: `div[data-testid="stStatusWidget"]`
Property: `visibility: hidden;`

### Requirement: Branding Animation
The loader MUST simulate the "Growing" logo style.

#### Scenario: Animation Logic
- **Color**: `#D9FF41` (Neon Lime).
- **Effect**: `stroke-dasharray` animation (drawing line).
- **Text**: "CRESCENDO DADOS..." in uppercase, neon font.
- **SVG Path**: `d="M 50 20 A 30 30 0 0 0 20 50 A 30 30 0 1 0 50 80 L 50 60"` (Simple G shape).
