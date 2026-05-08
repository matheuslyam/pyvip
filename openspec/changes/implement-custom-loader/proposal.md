# Proposal: Feature - "The Drawing G" Custom Loader

## 1. Goal
Replace the default (generic) Streamlit loading spinner with a custom, on-brand animation ("The Drawing G") that simulates the logo being drawn in neon green.

## 2. Context
"Luna" (Design Lead) provided specific CSS/SVG specifications. The default loader breaks the immersion of the new "Obsidian/Neon" theme. We need to override Streamlit's internal CSS to hide the default widget and inject our own overlay.

## 3. Execution Strategy
- **Component Module**: Create `modules/ui_loader.py` to keep `app.py` clean.
- **CSS Hacking**: Use `st.markdown` with specific selectors (`div[data-testid="stStatusWidget"]`) to hide the native spinner.
- **SVG Animation**: Implement the CSS `@keyframes draw` logic using the provided SVG path.
- **Integration**: Call this function at the very top of `app.py`.

## 4. Outcome
- **Visual**: Users see a Neon Green "G" drawing itself instead of the standard blue circle.
- **Vibe**: Professional, branded "loading" state.
