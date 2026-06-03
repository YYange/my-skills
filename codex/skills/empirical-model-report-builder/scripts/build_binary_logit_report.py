#!/usr/bin/env python3
"""Generic binary Logit empirical report builder.

Usage:
  python build_binary_logit_report.py config.json

The config must include:
  data_path, output_dir, dv, ivs, moderator, controls
Optional:
  cluster, excluded_controls, labels, language
"""

from pathlib import Path
import json
import re
import sys

import numpy as np
import pandas as pd
import statsmodels.api as sm
from statsmodels.stats.outliers_influence import variance_inflation_factor


def fmt(value, digits=3):
    if value is None or pd.isna(value) or not np.isfinite(float(value)):
        return "-"
    value = float(value)
    if abs(value) < 0.0005:
        value = 0.0
    return f"{value:.{digits}f}"


def stars(p):
    if pd.isna(p):
        return ""
    return "***" if p < 0.01 else "**" if p < 0.05 else "*" if p < 0.10 else ""


def md_table(headers, rows, aligns=None):
    aligns = aligns or ["---"] * len(headers)
    lines = ["| " + " | ".join(headers) + " |", "| " + " | ".join(aligns) + " |"]
    lines.extend("| " + " | ".join(str(cell) for cell in row) + " |" for row in rows)
    return "\n".join(lines)


def read_data(path):
    path = Path(path)
    if path.suffix.lower() == ".csv":
        return pd.read_csv(path)
    if path.suffix.lower() in {".xlsx", ".xls"}:
        return pd.read_excel(path)
    if path.suffix.lower() == ".parquet":
        return pd.read_parquet(path)
    raise ValueError(f"Unsupported data format: {path.suffix}")


def validate_config(cfg, df):
    required = ["data_path", "output_dir", "dv", "ivs", "moderator", "controls"]
    missing = [key for key in required if key not in cfg or cfg[key] in (None, "", [])]
    if missing:
        raise ValueError("Missing config fields: " + ", ".join(missing))
    if len(cfg["ivs"]) < 3:
        raise ValueError("At least three independent variables are required.")
    needed = [cfg["dv"], cfg["moderator"]] + cfg["ivs"] + cfg["controls"]
    if cfg.get("cluster"):
        needed.append(cfg["cluster"])
    absent = [col for col in needed if col not in df.columns]
    if absent:
        raise ValueError("Variables not found in data: " + ", ".join(absent))


def fit_models(df, cfg):
    dv, ivs, moderator, controls = cfg["dv"], cfg["ivs"], cfg["moderator"], cfg["controls"]
    cluster = cfg.get("cluster")
    used_cols = [dv, moderator] + ivs + controls + ([cluster] if cluster else [])
    data = df[used_cols].dropna().copy()
    for col in data.columns:
        if data[col].dtype == bool:
            data[col] = data[col].astype(int)
    raw = data.copy()
    binary_like = set(data[dv].dropna().unique()).issubset({0, 1, 0.0, 1.0})
    if not binary_like:
        raise ValueError(f"{dv} is not binary; choose another estimator before using this script.")
    continuous = [moderator] + [c for c in controls if data[c].nunique(dropna=True) > 2]
    for col in continuous:
        series = data[col].astype(float)
        sd = series.std(ddof=0)
        if sd == 0:
            raise ValueError(f"Cannot standardize constant variable: {col}")
        data[col] = (series - series.mean()) / sd
    for iv in ivs:
        data[f"{iv}:M"] = data[iv].astype(float) * data[moderator].astype(float)
    specs = {
        "Model 1": controls,
        "Model 2": ivs + controls,
        "Model 3": ivs + [moderator] + controls,
        "Model 4": ivs + [moderator] + [f"{iv}:M" for iv in ivs] + controls,
    }
    results = {}
    for name, cols in specs.items():
        x = sm.add_constant(data[cols].astype(float), has_constant="add")
        model = sm.GLM(data[dv].astype(float), x, family=sm.families.Binomial())
        if cluster:
            results[name] = model.fit(maxiter=100, cov_type="cluster", cov_kwds={"groups": data[cluster]})
        else:
            results[name] = model.fit(maxiter=100, cov_type="HC1")
    return data, raw, specs, results


def vif(data, cols):
    x = sm.add_constant(data[cols].astype(float), has_constant="add")
    out = {}
    for i, col in enumerate(x.columns):
        if col != "const":
            out[col] = variance_inflation_factor(x.values, i)
    return out


def build_report(df, data, raw, specs, results, cfg):
    labels = cfg.get("labels", {})
    label = lambda v: labels.get(v, v)
    dv, ivs, moderator, controls = cfg["dv"], cfg["ivs"], cfg["moderator"], cfg["controls"]
    cluster = cfg.get("cluster")
    variables = [dv] + ivs + [moderator] + controls
    desc = raw[variables].describe().T[["mean", "std", "min", "max"]]
    vif_main = vif(data, ivs + [moderator] + controls)
    var_rows = [("DV", dv, label(dv), "Binary outcome")]
    var_rows += [("IV", iv, label(iv), "Focal independent variable") for iv in ivs]
    var_rows += [("Moderator", moderator, label(moderator), "Standardized for estimation")]
    var_rows += [("CV", c, label(c), "Control variable") for c in controls]
    desc_rows = [(label(v), v, fmt(desc.loc[v, "mean"]), fmt(desc.loc[v, "std"]), fmt(desc.loc[v, "min"]), fmt(desc.loc[v, "max"]), "-" if v == dv else fmt(vif_main.get(v))) for v in variables]
    row_defs = [(label(iv), iv) for iv in ivs] + [(label(moderator), moderator)] + [(f"{label(iv)} × {label(moderator)}", f"{iv}:M") for iv in ivs] + [(label(c), c) for c in controls]
    model_rows = []
    for row_label, var in row_defs:
        model_rows.append(tuple([row_label] + [f"{fmt(results[m].params[var])}{stars(results[m].pvalues[var])}" if var in results[m].params.index else "-" for m in specs]))
        model_rows.append(tuple([""] + [f"({fmt(results[m].bse[var])})" if var in results[m].bse.index else "" for m in specs]))
    model_rows += [
        tuple(["Observations"] + [str(int(results[m].nobs)) for m in specs]),
        tuple(["Pseudo R²"] + [fmt(1 - results[m].llf / results[m].llnull) for m in specs]),
        tuple(["Log-likelihood"] + [fmt(results[m].llf) for m in specs]),
        tuple(["AIC"] + [fmt(results[m].aic) for m in specs]),
    ]
    if cluster:
        model_rows.insert(-3, tuple(["Clusters"] + [str(raw[cluster].nunique()) for _ in specs]))
    excluded = ", ".join(f"`{c}`" for c in cfg.get("excluded_controls", [])) or "None"
    return f"""# {cfg.get('title', 'Empirical Model Report')}

## 1. 变量定义与测量

Excluded controls: {excluded}

{md_table(['Type','Variables','Definition','Measurements'], var_rows)}

## 2. 概念模型

```mermaid
flowchart LR
    A1[\"{label(ivs[0])}\"] --> Y[\"{label(dv)}\"]
    A2[\"{label(ivs[1])}\"] --> Y
    A3[\"{label(ivs[2])}\"] --> Y
    M[\"{label(moderator)}\"] -. moderates .-> A1
    M -. moderates .-> A2
    M -. moderates .-> A3
```

## 3. 描述性统计与诊断

{md_table(['Variable','Code','Mean','SD','Min','Max','VIF'], desc_rows, ['---','---','---:','---:','---:','---:','---:'])}

## 4. 模型结果

{md_table(['Variables'] + list(specs), model_rows, ['---','---:','---:','---:','---:'])}

注：括号内为稳健标准误；* p < 0.10，** p < 0.05，*** p < 0.01。连续变量在估计中标准化，描述性统计为原始尺度。

## 5. 稳健性与边际效应

Use the fitted Model 4 to compute robustness checks and marginal effects appropriate to the specific manuscript.

## 6. 结果解读

Interpret Model 4 first. Describe coefficient signs, significance, interaction patterns, model scale, and non-causal limits.
"""


def verify_report(text, excluded):
    for heading in ["## 1. 变量定义与测量", "## 2. 概念模型", "## 3. 描述性统计与诊断", "## 4. 模型结果", "## 5. 稳健性与边际效应", "## 6. 结果解读"]:
        assert heading in text, f"Missing heading: {heading}"
    for item in excluded:
        assert text.count(item) == 1, f"Excluded control appears unexpectedly: {item}"
    bad = [m.group(0) for m in re.finditer(r"(?<![\w.])-?\d+\.(\d+)(?![\w.])", text) if len(m.group(1)) > 3]
    assert not bad, f"Numbers with more than 3 decimals: {bad[:5]}"


def main():
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    cfg = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    df = read_data(cfg["data_path"])
    validate_config(cfg, df)
    data, raw, specs, results = fit_models(df, cfg)
    report = build_report(df, data, raw, specs, results, cfg)
    verify_report(report, cfg.get("excluded_controls", []))
    out_dir = Path(cfg["output_dir"])
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "empirical_report.md").write_text(report, encoding="utf-8")
    print(out_dir / "empirical_report.md")


if __name__ == "__main__":
    main()
