
import pandas as pd


def get_unique_cities(path="data/cleaned_data.csv"):
    """Return sorted list of unique cities."""
    df = pd.read_csv(path, usecols=['city'])
    cities = set()
    for item in df['city'].dropna():
        cities.add(str(item).split(',')[-1].strip())
    return sorted(cities)


def get_unique_cuisines(path="data/cleaned_data.csv"):
    """Return sorted list of unique cuisines (after splitting comma-separated)."""
    df = pd.read_csv(path, usecols=['cuisine'])
    all_cuisines = set()
    for item in df['cuisine'].dropna():
        for c in item.split(','):
            all_cuisines.add(c.strip())
    return sorted(list(all_cuisines))
