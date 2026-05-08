# Proposal: Sprint 3.1 - Design Foundation (Theme & CSS)

## 1. Goal
Establish the visual identity of "Bruna Analytics" by applying the Obsidian/Neon color palette, custom CSS for UI components, and the client's branding (Logo).

## 2. Context
The functionality is complete (Sprint 2). Now we need to apply the "Skin". We are moving from the default Streamlit look to a custom "High-End SaaS" aesthetic defined by the Design Spec.

## 3. Execution Strategy
- **Theme Config**: Create `.streamlit/config.toml` to set the base Streamlit colors (Primary, Background, Text).
- **CSS Injection**: Update `app.py` to inject custom CSS that handles:
  - Importing the 'Inter' font.
  - Styling cards (`div[data-testid="metric-container"]`) with `#141416` background and rounded borders.
  - Hiding default elements that break immersion.
- **Sidebar Update**: Replace the text header with the growing branca.png logo and rename the browser tab/page title.

## 4. Outcome
- **Visuals**: The app will have the dark "Obsidian" background and neon accents immediately upon reload.
- **Branding**: The sidebar will display the Growing logo.
