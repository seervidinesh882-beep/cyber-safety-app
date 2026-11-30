# Risk Analyzer Engine — Technical Handoff & Contract (v1)

## 1. How to Train & Run
- **Train & Evaluate:** `python3 train_model.py` (stratified 80/20 split, `random_state=42`, exports `.joblib` artifacts and `models/evaluation_metrics.json`).
- **Run Tests:** `python3 -m pytest -v`

## 2. Score Interpretation & Risk Bands
- `0–19` (**LOW**): No strong fraud indicators detected; standard verification still advised.
- `20–44` (**CAUTION**): Minor signals or external links present; verify sender independently.
- `45–69` (**SUSPICIOUS**): Multiple fraud cues or suspicious URL structure detected.
- `70–100` (**HIGH**): Strong multi-signal fraud pattern (urgency + credential request + lookalike link).
- *Note:* Scores are composite decision-support indices combining rule-based indicators (60%) and TF-IDF Logistic Regression confidence (40%), not calibrated probabilities.

## 3. Frozen Output Contract (`RiskAnalyzer.evaluate_text(text)`)
Returns `risk_score`, `risk_level`, `summary`, `indicators`, `url_findings`, `recommendations`, and `disclaimer`.

## 4. Known Limitations
- Trained on a compact 60-sample synthetic Indian digital fraud dataset.
- URL analysis inspects structural properties only; it never fetches or visits live links.
