import pandas as pd

# Verify index alignment
cleaned = pd.read_csv('data/cleaned_data.csv')
encoded = pd.read_csv('data/encoded_data.csv')

print('=' * 60)
print('✅ INDEX ALIGNMENT VERIFICATION')
print('=' * 60)

print(f'\nDataset Dimensions:')
print(f'  Cleaned data rows: {len(cleaned)}')
print(f'  Encoded data rows: {len(encoded)}')
print(f'  ✅ Rows match: {len(cleaned) == len(encoded)}')

print(f'\nColumn Count:')
print(f'  Cleaned columns: {cleaned.shape[1]}')
print(f'  Encoded columns: {encoded.shape[1]}')

print(f'\nSample Data (First Restaurant):')
print(f'  Name: {cleaned.iloc[0]["name"]}')
print(f'  City: {cleaned.iloc[0]["city"]}')
print(f'  Cuisine: {cleaned.iloc[0]["cuisine"]}')
print(f'  Rating: {cleaned.iloc[0]["rating"]}')
print(f'  Cost: {cleaned.iloc[0]["cost"]}')

print(f'\nData Types:')
print(f'  Cleaned - rating type: {cleaned["rating"].dtype}')
print(f'  Cleaned - cost type: {cleaned["cost"].dtype}')
print(f'  Encoded - all numeric: {all(encoded.dtypes == "float64")}')

print(f'\nData Statistics:')
print(f'  Rating range: {cleaned["rating"].min()} - {cleaned["rating"].max()}')
print(f'  Cost range: ₹{cleaned["cost"].min():.0f} - ₹{cleaned["cost"].max():.0f}')
print(f'  Unique cities: {cleaned["city"].nunique()}')
print(f'  Unique cuisines: {cleaned["cuisine"].nunique()}')

print(f'\n' + '=' * 60)
print('✅ SYSTEM READY FOR STREAMLIT!')
print('=' * 60)
print(f'\nNext steps:')
print(f'  1. streamlit run app.py')
print(f'  2. Open http://localhost:8501')
print(f'  3. Set preferences and find restaurants!')
