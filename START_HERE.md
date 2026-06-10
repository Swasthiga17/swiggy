# 🚀 START HERE - Swiggy Recommendation System

## ⚡ Get Started in 3 Commands

Open PowerShell and run:

```bash
# 1. Go to project folder
cd c:\Users\lenovo\swiggy_recommendation

# 2. Prepare data (generates cleaned and encoded files)
python src/preprocess.py

# 3. Launch the app
streamlit run app.py
```

**That's it!** 🎉 The app opens automatically in your browser.

---

## 📍 What to Do in the App

1. **Left Sidebar** → Set your preferences:
   - Pick a City
   - Pick a Cuisine
   - Set Rating range (default 3.5)
   - Set Budget in ₹ (default 500)
   - Set minimum ratings (default 100)

2. **Click** → "🔎 Find Restaurants" button

3. **View** → Recommended restaurants with:
   - ⭐ Rating
   - 💰 Cost
   - 📊 Match Score (%)
   - 🔗 Swiggy link

4. **Expand** → "📊 View as Table" for detailed comparison

---

## 📁 What's Included

✅ **Complete System:**
- Data cleaning pipeline
- Recommendation engine
- Beautiful web interface

✅ **Sample Data:**
- 60 restaurants
- 7 cities
- 21+ cuisines

✅ **Full Documentation:**
- README.md (How it works)
- QUICKSTART.md (5-min setup)
- COMPLETION_SUMMARY.md (Detailed report)
- PROJECT_REPORT.md (Technical analysis)
- STATUS_DASHBOARD.md (Status overview)

---

## 🎯 Try These Searches

### Search 1: Budget Biryani 🍛
```
City: Bangalore
Cuisine: Biryani
Max Cost: 250
Min Rating: 4.2
```

### Search 2: Premium Seafood 🦐
```
City: Mumbai
Cuisine: Seafood
Max Cost: 600
Min Rating: 4.4
```

### Search 3: Affordable Food 🍜
```
City: Kolkata
Cuisine: Street Food
Max Cost: 150
Min Rating: 4.0
```

---

## 🆘 Troubleshooting

| Problem | Fix |
|---------|-----|
| "ModuleNotFoundError" | Run: `pip install -r requirements.txt` |
| Streamlit won't launch | Check port: `streamlit run app.py --server.port 8502` |
| "Please run preprocessing first" | Run: `python src/preprocess.py` |

---

## 📚 Learn More

For detailed explanations, read:
- **README.md** - Full system guide
- **QUICKSTART.md** - Step-by-step setup
- **PROJECT_REPORT.md** - Technical details

---

## 🎊 You're Ready!

Everything is set up and tested. Just run those 3 commands above! 🚀

**Expected results:**
- ✅ Data preprocessed in 1-2 seconds
- ✅ App launches at http://localhost:8501
- ✅ Get restaurant recommendations instantly

---

## 🍽️ Enjoy your recommendations!
