# Day 38 (prompt templates and eval aggregation)
1. `render(template, vars)`: replace `{{name}}` placeholders with vars[name]; raise KeyError listing missing names (sorted, comma-joined) if any are absent. Extra vars are ignored.
2. `confusion(y_true, y_pred)`: return {"tp","fp","fn","tn"} for boolean labels.
3. `macro_f1(y_true, y_pred)`: list of string labels; mean F1 over labels present in y_true (F1 = 0 when precision+recall = 0).
Retro: note what you looked up.
