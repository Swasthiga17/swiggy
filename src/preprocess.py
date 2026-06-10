import pandas as pd
import numpy as np
import pickle
import os
from sklearn.preprocessing import OneHotEncoder

def clean_data(input_path="data/swiggy.csv"):
    """Load and clean the raw Swiggy dataset."""
    df = pd.read_csv(input_path)
    print(f"Original shape: {df.shape}")

    # Drop duplicates
    df.drop_duplicates(inplace=True)
    print(f"After duplicate removal: {df.shape}")

    # Clean 'rating' column: replace '--' with NaN
    df['rating'] = df['rating'].replace('--', np.nan)
    df['rating'] = pd.to_numeric(df['rating'], errors='coerce')

    # Clean 'rating_count': extract numeric part (e.g. "100+ ratings" → 100)
    df['rating_count'] = df['rating_count'].str.extract(r'(\d+)').astype(float)

    # Clean 'cost': remove ₹ symbol and convert to float
    df['cost'] = df['cost'].str.replace('₹', '').str.replace(',', '').str.strip()
    df['cost'] = pd.to_numeric(df['cost'], errors='coerce')

    # Drop rows with missing critical fields
    df.dropna(subset=['name', 'city', 'rating', 'cost', 'cuisine'], inplace=True)
    df.reset_index(drop=True, inplace=True)

    print(f"After cleaning: {df.shape}")
    return df


def encode_data(df):
    """One-Hot Encode categorical columns."""
    cat_features = ['city', 'cuisine']
    num_features = ['rating', 'rating_count', 'cost']

    # Fill rating_count nulls with median
    df['rating_count'] = df['rating_count'].fillna(df['rating_count'].median())

    # Fit encoder on categorical
    encoder = OneHotEncoder(sparse_output=False, handle_unknown='ignore')
    encoded_cats = encoder.fit_transform(df[cat_features])
    encoded_df = pd.DataFrame(
        encoded_cats,
        columns=encoder.get_feature_names_out(cat_features)
    )

    # Combine with numerical columns
    numerical = df[num_features].reset_index(drop=True)
    final_encoded = pd.concat([numerical.reset_index(drop=True),
                                encoded_df.reset_index(drop=True)], axis=1)

    return final_encoded, encoder


if __name__ == "__main__":
    os.makedirs("data", exist_ok=True)
    os.makedirs("models", exist_ok=True)

    # Step 1: Clean
    cleaned_df = clean_data("data/swiggy.csv")
    cleaned_df.to_csv("data/cleaned_data.csv", index=False)
    print("✅ Saved: data/cleaned_data.csv")

    # Step 2: Encode
    encoded_df, encoder = encode_data(cleaned_df.copy())
    encoded_df.to_csv("data/encoded_data.csv", index=False)
    print("✅ Saved: data/encoded_data.csv")

    # Step 3: Save encoder
    with open("models/encoder.pkl", "wb") as f:
        pickle.dump(encoder, f)
    print("✅ Saved: models/encoder.pkl")

    print(f"\nCleaned rows: {len(cleaned_df)}")
    print(f"Encoded columns: {encoded_df.shape[1]}")