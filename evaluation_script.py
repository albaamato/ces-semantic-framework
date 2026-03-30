#!/usr/bin/env python3
"""
Minimal reproducibility script for:
A Semantic Decision-Support Framework for the Assessment of Cultural Ecosystem Services

This script reads the synthetic sample dataset, computes an aggregate perception score,
and then combines it with the other normalized criteria through a weighted sum.

Expected input file:
    synthetic_sample.csv

Outputs:
    - perception score
    - final CES score
"""

from __future__ import annotations

import argparse
from pathlib import Path
import pandas as pd


DEFAULT_WEIGHTS = {
    "cultural_relevance": 0.45,
    "perception_score": 0.35,
    "contextual_accessibility": 0.20,
}


def compute_scores(csv_path: Path) -> dict:
    """Compute the perception score and final CES score from the synthetic sample."""
    df = pd.read_csv(csv_path)

    required_columns = {
        "model_score",
        "cultural_relevance",
        "contextual_accessibility",
    }
    missing = required_columns - set(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")

    perception_score = float(df["model_score"].mean())
    cultural_relevance = float(df["cultural_relevance"].iloc[0])
    contextual_accessibility = float(df["contextual_accessibility"].iloc[0])

    final_score = (
        DEFAULT_WEIGHTS["cultural_relevance"] * cultural_relevance
        + DEFAULT_WEIGHTS["perception_score"] * perception_score
        + DEFAULT_WEIGHTS["contextual_accessibility"] * contextual_accessibility
    )

    return {
        "perception_score": round(perception_score, 3),
        "cultural_relevance": round(cultural_relevance, 3),
        "contextual_accessibility": round(contextual_accessibility, 3),
        "final_ces_score": round(final_score, 3),
    }


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Compute perception and CES scores from the synthetic sample."
    )
    parser.add_argument(
        "csv_path",
        nargs="?",
        default="synthetic_sample.csv",
        help="Path to the synthetic CSV file (default: synthetic_sample.csv)",
    )
    args = parser.parse_args()

    csv_path = Path(args.csv_path)
    if not csv_path.exists():
        raise FileNotFoundError(f"Input file not found: {csv_path}")

    results = compute_scores(csv_path)

    print("=== CES Evaluation Results ===")
    print(f"Cultural relevance:       {results['cultural_relevance']}")
    print(f"Perception score:         {results['perception_score']}")
    print(f"Contextual accessibility: {results['contextual_accessibility']}")
    print(f"Final CES score:          {results['final_ces_score']}")


if __name__ == "__main__":
    main()
