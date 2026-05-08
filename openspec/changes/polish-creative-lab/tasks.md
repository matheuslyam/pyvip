## 1. Implementation
- [x] update_utils_cleaner: Add `clean_creative_name(text)` to `modules/utils.py` (remove 'Img_', 'Vid_', replace '_' with ' ').
- [x] refactor_creative_charts: Update `plot_format_battle` and `plot_creative_matrix` in `modules/charts.py` to translate titles (Spend->Investimento) and ensure legends are in PT-BR.
- [x] refactor_creative_ui: In `app.py`, update the "Unicórnios" and "Zumbis" loop to use `utils.clean_creative_name` and translate "Spend" to "Invest.".

## 2. Verification
- [x] Verify visually that Creative names in cards are clean (e.g., "Depoimento" instead of "Vid_Depoimento").
- [x] Verify visually that cards say "Invest." instead of "Spend".
- [x] Verify visually that Chart Legends/Titles use "Investimento", "Imagem", "Vídeo".
