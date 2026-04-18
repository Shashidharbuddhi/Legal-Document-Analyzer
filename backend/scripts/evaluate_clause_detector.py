import json
from collections import defaultdict
from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.append(str(PROJECT_ROOT))

from app.services.clause_detector import CLAUSE_DEFINITIONS, ClauseDetector


def safe_divide(numerator: float, denominator: float) -> float:
    return numerator / denominator if denominator else 0.0


def load_examples() -> list[dict]:
    dataset_path = PROJECT_ROOT / "data" / "evaluation" / "clause_eval.json"
    return json.loads(dataset_path.read_text(encoding="utf-8"))


def evaluate(examples: list[dict]) -> dict:
    detector = ClauseDetector()
    labels = [clause.name for clause in CLAUSE_DEFINITIONS]

    actual = [item["label"] for item in examples]
    predicted = [detector.classify(item["text"])["name"] for item in examples]

    matrix = {
        actual_label: {predicted_label: 0 for predicted_label in labels}
        for actual_label in labels
    }

    for truth, guess in zip(actual, predicted, strict=True):
        if guess not in matrix[truth]:
            continue
        matrix[truth][guess] += 1

    report = {}
    correct = 0
    total = len(actual)

    for label in labels:
        tp = matrix[label][label]
        fp = sum(matrix[other][label] for other in labels if other != label)
        fn = sum(matrix[label][other] for other in labels if other != label)
        support = sum(matrix[label].values())

        precision = safe_divide(tp, tp + fp)
        recall = safe_divide(tp, tp + fn)
        f1 = safe_divide(2 * precision * recall, precision + recall)

        report[label] = {
            "precision": round(precision, 3),
            "recall": round(recall, 3),
            "f1_score": round(f1, 3),
            "support": support,
        }
        correct += tp

    macro_precision = sum(item["precision"] for item in report.values()) / len(labels)
    macro_recall = sum(item["recall"] for item in report.values()) / len(labels)
    macro_f1 = sum(item["f1_score"] for item in report.values()) / len(labels)
    accuracy = safe_divide(correct, total)

    return {
        "accuracy": round(accuracy, 3),
        "classification_report": report,
        "macro_avg": {
            "precision": round(macro_precision, 3),
            "recall": round(macro_recall, 3),
            "f1_score": round(macro_f1, 3),
            "support": total,
        },
        "confusion_matrix": matrix,
        "predictions": [
            {
                "text": item["text"],
                "actual": truth,
                "predicted": guess,
            }
            for item, truth, guess in zip(examples, actual, predicted, strict=True)
        ],
    }


def main() -> None:
    examples = load_examples()
    results = evaluate(examples)
    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
