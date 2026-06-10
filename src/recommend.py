import pandas as pd
import numpy as np


def load_data():
    """Load cleaned restaurant data."""
    return pd.read_csv("data/cleaned_data.csv")


def _normalize_text(value):
    return str(value).strip().lower()


def _matches_text(series, selected_value):
    selected = _normalize_text(selected_value)
    return series.fillna("").astype(str).str.lower().str.contains(selected, regex=False)


def get_recommendations(user_input: dict, top_n: int = 5):
    """Return recommendations that match location and cuisine preferences."""
    cleaned = load_data()

    required_columns = ['city', 'cuisine', 'rating', 'rating_count', 'cost']
    missing_columns = [col for col in required_columns if col not in cleaned.columns]
    if missing_columns:
        raise ValueError(f"Missing required columns in cleaned_data.csv: {missing_columns}")

    candidates = cleaned.copy()
    candidates['rating_count'] = pd.to_numeric(candidates['rating_count'], errors='coerce').fillna(0)
    candidates['rating'] = pd.to_numeric(candidates['rating'], errors='coerce')
    candidates['cost'] = pd.to_numeric(candidates['cost'], errors='coerce')

    city_mask = _matches_text(candidates['city'], user_input['city'])
    cuisine_mask = _matches_text(candidates['cuisine'], user_input['cuisine'])
    rating_mask = candidates['rating'] >= float(user_input['rating'])
    cost_mask = candidates['cost'] <= float(user_input['cost'])
    rating_count_mask = candidates['rating_count'] >= float(user_input['rating_count'])

    candidates = candidates[
        city_mask & cuisine_mask & rating_mask & cost_mask & rating_count_mask
    ].copy()

    if candidates.empty:
        return candidates

    max_rating_count = max(candidates['rating_count'].max(), 1)
    max_cost = max(float(user_input['cost']), 1)

    candidates['similarity_score'] = (
        0.45 * (candidates['rating'] / 5.0)
        + 0.30 * (np.log1p(candidates['rating_count']) / np.log1p(max_rating_count))
        + 0.25 * (1 - (candidates['cost'] / max_cost).clip(upper=1))
    ).round(4)

    recommendations = candidates.sort_values(
        by=['similarity_score', 'rating', 'rating_count'],
        ascending=[False, False, False]
    ).head(top_n).reset_index(drop=True)

    return recommendations


if __name__ == "__main__":
    # Quick test
    test_input = {
        'city': 'Chennai',
        'cuisine': 'Biryani',
        'rating': 4.0,
        'rating_count': 200,
        'cost': 250
    }
    results = get_recommendations(test_input, top_n=5)
    print(results[['name', 'city', 'cuisine', 'rating', 'cost', 'similarity_score']])
