import re
import shutil
from pathlib import Path

import pandas as pd


def export(project):
    project = Path(project)
    report = project / "report"
    table_dir = report / "tables"
    table_dir.mkdir(parents=True, exist_ok=True)
    csv_files = sorted((project / "tables").glob("*.csv"))
    row_labels = {
        "q1_audit": "feature", "q2_error_examples": "row",
        "q3_correlated_coefs": "feature", "q3_large_residuals": "row",
        "q4_feature_importance": "feature",
        "q5_cv_folds": "model", "q5_robustness": "model", "q5_missingness": "model",
        "q5_criteria_raw": "model", "q5_criteria_scores": "model",
        "q5_random_weight_wins": "model",
    }
    for csv in csv_files:
        name = csv.stem
        if any(part in name for part in ("grid_", "ridge_alpha", "lasso_alpha")):
            continue
        if name == "q5_selected_confusion":
            frame = pd.read_csv(csv, header=None, names=["predicted <=50K", "predicted >50K"])
            frame.insert(0, "actual", ["<=50K", ">50K"])
        else:
            frame = pd.read_csv(csv).rename(columns={"Unnamed: 0": row_labels.get(name, "row")})
        if name == "q2_cv_results":
            frame["best_params"] = (
                frame["best_params"].str.replace("clf__", "", regex=False)
                .str.replace("pre__num__bin__", "", regex=False)
                .str.replace("'", "", regex=False)
                .str.strip("{}")
            )
        if name == "q4_feature_importance":
            frame.columns = ["Feature", "RF impurity", "RF perm. mean", "RF perm. SD",
                             "GB impurity", "GB perm. mean", "GB perm. SD"]
        if name == "q2_val_results":
            frame = frame.drop(columns=["pr_auc"]).rename(columns={"average_precision": "PR-AUC (AP)"})
        if name == "q5_missingness":
            frame = frame.rename(columns={column: f"{float(column):.0%}"
                                          for column in frame.columns if column != "model"})
        if name == "q2_error_examples":
            frame = frame.drop(columns=["race", "sex", "native-country", "confidence"])
            frame = frame.rename(columns={"education-num": "Edu. years", "marital-status": "Marital status",
                                           "capital-gain": "Cap. gain", "capital-loss": "Cap. loss",
                                           "hours-per-week": "Hours/week",
                                           "p_>50K": "P(>50K)"})
        if name == "q5_final_test":
            frame.columns = ["Model", "Selected", "Accuracy", "Macro-F1", "ROC-AUC", "PR-AUC", "AP",
                             "Recall <=50K", "Recall >50K", "Prec. >50K", "Val Macro-F1"]
        def format_number(value):
            if abs(value) >= 1e7 or 0 < abs(value) < 1e-4:
                return f"{value:.4g}"
            if abs(value) >= 1000:
                return f"{value:.0f}"
            return f"{value:.4f}"
        frame.to_latex(table_dir / f"{name}.tex", index=False, escape=True,
                       float_format=format_number, na_rep="--", encoding="utf-8")
    shutil.copytree(project / "figures", report / "figures", dirs_exist_ok=True)
    main = (report / "main.tex").read_text(encoding="utf-8")
    tables = re.findall(r"(?m)^\s*\\tab\{([^}]+)\}", main)
    figures = re.findall(r"(?m)^\s*\\fig\{([^}]+)\}", main)
    missing = [
        *(f"tables/{name}.tex" for name in tables if not (table_dir / f"{name}.tex").is_file()),
        *(f"figures/{name}.png" for name in figures if not (report / "figures" / f"{name}.png").is_file()),
    ]
    if missing:
        raise FileNotFoundError("Missing report assets: " + ", ".join(missing))
    print(f"Verified all {len(tables)} referenced tables and {len(figures)} referenced figures.")
    print(f"Exported {len(list(table_dir.glob('*.tex')))} LaTeX tables.")


if __name__ == "__main__":
    export(Path(__file__).resolve().parent.parent)

