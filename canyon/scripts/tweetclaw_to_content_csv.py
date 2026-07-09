import json
import sys
from pathlib import Path

import pandas as pd

TEXT_COLUMNS = ["title", "text", "tweet_text", "full_text", "content", "caption"]
LIKE_COLUMNS = ["likes", "like_count", "favorite_count"]
COMMENT_COLUMNS = ["comments", "reply_count", "replies"]
VIEW_COLUMNS = ["views", "view_count", "impressions"]
SENTIMENT_COLUMNS = ["sentiment", "sentiment_label", "label"]


def first_column(df, candidates):
    for candidate in candidates:
        if candidate in df.columns:
            return candidate
    return None


def numeric_series(df, candidates):
    column = first_column(df, candidates)
    if column is None:
        return pd.Series([0] * len(df), index=df.index)
    return pd.to_numeric(df[column], errors="coerce").fillna(0).astype(int)


def load_export(path):
    suffix = path.suffix.lower()
    if suffix == ".csv":
        return pd.read_csv(path)
    if suffix == ".json":
        payload = json.loads(path.read_text())
        if isinstance(payload, dict):
            payload = payload.get("tweets", payload.get("data", payload.get("items", [])))
        return pd.DataFrame(payload)
    if suffix in {".jsonl", ".ndjson"}:
        rows = [json.loads(line) for line in path.read_text().splitlines() if line.strip()]
        return pd.DataFrame(rows)
    raise ValueError("Input must be CSV, JSON, JSONL, or NDJSON.")


def emotion_score(sentiment):
    normalized = str(sentiment).strip().lower()
    if normalized == "positive":
        return 85
    if normalized == "negative":
        return 35
    return 60


def normalize_export(df):
    text_column = first_column(df, TEXT_COLUMNS)
    if text_column is None:
        raise ValueError("Export needs a text column such as text, tweet_text, full_text, content, or caption.")

    text = df[text_column].fillna("").astype(str).str.strip()
    sentiment_column = first_column(df, SENTIMENT_COLUMNS)
    sentiment = df[sentiment_column].fillna("Neutral") if sentiment_column else "Neutral"

    normalized = pd.DataFrame()
    normalized["title"] = text
    normalized["platform"] = "Twitter"
    normalized["views"] = numeric_series(df, VIEW_COLUMNS)
    normalized["likes"] = numeric_series(df, LIKE_COLUMNS)
    normalized["comments"] = numeric_series(df, COMMENT_COLUMNS)
    normalized["emotion"] = sentiment
    normalized["emotion_score"] = normalized["emotion"].apply(emotion_score)
    normalized = normalized[normalized["title"] != ""].copy()
    if normalized.empty:
        raise ValueError("Export has no non-empty text rows.")
    return normalized


def main():
    if len(sys.argv) != 3:
        raise SystemExit("Usage: python scripts/tweetclaw_to_content_csv.py <input> <output>")

    input_path = Path(sys.argv[1])
    output_path = Path(sys.argv[2])
    output_path.parent.mkdir(parents=True, exist_ok=True)
    normalize_export(load_export(input_path)).to_csv(output_path, index=False)


if __name__ == "__main__":
    main()
