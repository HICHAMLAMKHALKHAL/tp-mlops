"""Reproduce Orange3 Explain results from the TP8 tab-delimited inputs."""
import json
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split

from Orange.base import Model
from Orange.classification import RandomForestLearner
from Orange.data import Domain, Table
from Orange.evaluation import AUC
from orangecontrib.explain.explainer import explain_predictions, get_shap_values_and_colors
from orangecontrib.explain.inspection import permutation_feature_importance


ROOT = Path(__file__).resolve().parents[1]
data = Table(str(ROOT / "data" / "transactions_orange.tab"))
train_ids, test_ids = train_test_split(
    np.arange(len(data)), test_size=0.25, random_state=42,
    stratify=data.Y.ravel(),
)
train, test = data[train_ids], data[test_ids]
model = RandomForestLearner(n_estimators=100, random_state=0)(train)

# Use the same training/background split and the client case used by the GUI workflow.
client = Table.from_list(
    Domain(data.domain.attributes), [[1800.0, 30.0, 4.0, "1"]]
)
probabilities = model(client, Model.Probs)
background_ids = np.random.default_rng(0).choice(
    len(train), size=min(500, len(train)), replace=False
)
background = train[background_ids]
local_values, local_probabilities, transformed, _, baseline = explain_predictions(
    model, client, background
)
global_shap, attributes, sample_mask, _ = get_shap_values_and_colors(
    model, test[: min(300, len(test))]
)
permutation, permutation_names = permutation_feature_importance(
    model, test, AUC(), n_repeats=5
)

probability = float(probabilities[0, 1])
local = np.asarray(local_values[1][0], dtype=float)
result = {
    "orange_version": __import__("Orange").__version__,
    "addon_version": "0.6.11",
    "train_rows": len(train),
    "test_rows": len(test),
    "benali_probability": probability,
    "base_probability": float(np.asarray(baseline)[1]),
    "benali_shap_contributions": {
        name: float(value)
        for name, value in zip(
            [v.name for v in transformed.domain.attributes], local
        )
    },
    "feature_importance_auc_drop": {
        name: float(score)
        for name, score in zip(permutation_names, np.mean(permutation, axis=0))
    },
    "global_shap_mean_absolute": {
        name: float(np.abs(global_shap[1][sample_mask]).mean(axis=0)[i])
        for i, name in enumerate(attributes)
    },
}
out = ROOT / "reports" / "orange_xai.json"
out.write_text(json.dumps(result, indent=2), encoding="utf-8")

# Render the Orange Explain Prediction values in a compact waterfall figure.
contributions = result["benali_shap_contributions"]
ordered = [
    (name, contributions[name])
    for name in ("montant", "nuit=0", "nuit=1", "anciennete", "freq_24h")
]
fig, ax = plt.subplots(figsize=(9, 4.5))
running = result["base_probability"]
ax.scatter([-1], [running], color="#555555", zorder=3, label="Base")
ax.text(-1, running + 0.025, f"base {running:.3f}", ha="center", fontsize=9)
for i, (name, value) in enumerate(ordered):
    lower = running if value >= 0 else running + value
    ax.bar(i, abs(value), bottom=lower, width=0.64,
           color="#d94f45" if value >= 0 else "#3274a1")
    next_value = running + value
    ax.plot([i + 0.32, i + 0.68], [next_value, next_value],
            color="#888888", linewidth=0.8)
    ax.text(i, lower + abs(value) / 2, f"{value:+.3f}",
            ha="center", va="center", color="white", fontsize=9, fontweight="bold")
    running = next_value
ax.scatter([len(ordered)], [probability], color="#222222", zorder=3)
ax.text(len(ordered), probability + 0.025, f"P={probability:.3f}",
        ha="center", fontsize=9, fontweight="bold")
ax.set_xticks(range(-1, len(ordered) + 1),
              ["Base"] + [name for name, _ in ordered] + ["Prediction"])
ax.set_ylabel("Probabilité de fraude")
ax.set_ylim(0, 1.04)
ax.set_title("Orange Explain — transaction de Mme Benali")
ax.grid(axis="y", alpha=0.2)
fig.tight_layout()
fig.savefig(ROOT / "reports" / "orange_prediction.png", dpi=160)
plt.close(fig)
print(json.dumps(result, indent=2))
