# ⚡ Quick Start Guide

## 1️⃣ First Time Setup (2 minutes)

```bash
# Navigate to project
cd c:\Users\lenovo\swiggy_recommendation

# Install dependencies (one-time)
pip install -r requirements.txt
```

## 2️⃣ Prepare Data (1 minute)

```bash
# Generate processed datasets
python src/preprocess.py
```

**Expected output:**
```
Original shape: (60, 11)
After duplicate removal: (60, 11)
After cleaning: (60, 11)
✅ Saved: data/cleaned_data.csv
✅ Saved: data/encoded_data.csv
✅ Saved: models/encoder.pkl

Cleaned rows: 60
Encoded columns: 31
```

## 3️⃣ Launch App (1 minute)

```bash
# Start Streamlit application
streamlit run app.py
```

**Expected output:**
```
You can now view your Streamlit app in your browser.
Local URL: http://localhost:8501
```

Browser will open automatically or go to: http://localhost:8501

## 4️⃣ Use the App

1. **Open Streamlit** (already opened in browser)
2. **Set your preferences** in the left sidebar:
   - 📍 Select a **City**
   - 🍜 Select a **Cuisine**
   - ⭐ Set minimum **Rating** (default 3.5)
   - 💰 Set maximum **Cost** in ₹ (default 500)
   - 👥 Set minimum **Ratings Count** (default 100)
   - 📋 Select number of **Recommendations** (default 5)
3. **Click "🔎 Find Restaurants"** button
4. **View recommendations:**
   - Card view with ratings and match scores
   - Click "View on Swiggy" to open restaurant link
5. **Expand table view:**
   - Click "📊 View as Table" for detailed comparison

## 📊 Try These Searches

### Search 1: Budget Biryani
- City: **Bangalore**
- Cuisine: **Biryani**
- Max Cost: **₹250**
- Min Rating: **4.2**
- Results: **5 restaurants**

### Search 2: Premium Seafood
- City: **Mumbai**
- Cuisine: **Seafood**
- Max Cost: **₹600**
- Min Rating: **4.4**
- Results: **5 restaurants**

### Search 3: Affordable Street Food
- City: **Kolkata**
- Cuisine: **Street Food**
- Max Cost: **₹120**
- Min Rating: **4.0**
- Results: **3 restaurants**

## 🔄 Workflow Summary

```
Raw Data (swiggy.csv)
    ↓
[1] python src/preprocess.py
    ↓ Generates:
    ├── data/cleaned_data.csv (original data, cleaned)
    ├── data/encoded_data.csv (numerical features)
    └── models/encoder.pkl (for encoding user input)
    ↓
[2] streamlit run app.py
    ↓ Launches interactive UI
    ├── User inputs preferences
    ├── Recommendation engine processes
    └── Results displayed with scores
```

## ✅ Verification Checklist

After running `python src/preprocess.py`, verify:

- [ ] `data/cleaned_data.csv` exists (60 rows)
- [ ] `data/encoded_data.csv` exists (60 rows, 31 columns)
- [ ] `models/encoder.pkl` exists
- [ ] No errors in console

After running `streamlit run app.py`, verify:

- [ ] Browser opens at http://localhost:8501
- [ ] Sidebar shows cities dropdown (7 cities)
- [ ] Sidebar shows cuisines dropdown (20+ cuisines)
- [ ] All sliders and inputs work
- [ ] "Find Restaurants" button is clickable
- [ ] Results display with match scores

## 🆘 Troubleshooting

| Problem | Solution |
|---------|----------|
| `ModuleNotFoundError` | Run: `pip install -r requirements.txt` |
| "Please run preprocessing first" | Run: `python src/preprocess.py` |
| Streamlit port already in use | Run: `streamlit run app.py --server.port 8502` |
| No recommendations found | Adjust filters (less stringent) |
| App is slow | Normal with large datasets; preprocess once per dataset |

## 📁 File Structure After Setup

```
✅ Existing:
├── app.py
├── requirements.txt
├── README.md
├── src/
│   ├── preprocess.py
│   ├── recommend.py
│   └── utils.py
└── data/
    └── swiggy.csv

📝 Created after preprocessing:
├── data/
│   ├── cleaned_data.csv (NEW)
│   └── encoded_data.csv (NEW)
└── models/
    └── encoder.pkl (NEW)
```

## 🎓 Next Steps

- **Understand the code:** Read [README.md](README.md) for detailed explanation
- **Add your data:** Replace `data/swiggy.csv` with your own restaurant data
- **Customize:** Modify app.py to change UI or preprocess.py to change preprocessing
- **Deploy:** Use Streamlit Cloud to deploy online: https://streamlit.io/cloud

## 🚀 One-Line Restart

After initial setup, to restart the app:

```bash
cd c:\Users\lenovo\swiggy_recommendation && streamlit run app.py
```

Done! 🎉
