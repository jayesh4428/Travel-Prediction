# 🚀 Getting Started Guide

## Quick Start (Windows Users)

### Option 1: Using Batch File (Recommended for Windows)
1. Navigate to the project folder: `c:\Users\DELL\Desktop\ml`
2. Double-click **`run_app.bat`**
3. Your browser will automatically open the app at `http://localhost:8501`

### Option 2: Using Python Script
1. Open PowerShell or Command Prompt
2. Navigate to the folder:
   ```
   cd c:\Users\DELL\Desktop\ml
   ```
3. Run the Python script:
   ```
   python run_app.py
   ```

### Option 3: Direct Streamlit Command
1. Open PowerShell or Command Prompt
2. Navigate to the folder:
   ```
   cd c:\Users\DELL\Desktop\ml
   ```
3. Run:
   ```
   streamlit run app.py
   ```

## What to Expect

Once the app starts, you'll see:
```
  You can now view your Streamlit app in your browser.

  Local URL: http://localhost:8501
  Network URL: http://192.168.x.x:8501
```

Your browser will automatically open to the application. If it doesn't, manually open `http://localhost:8501`

## 📱 Application Features

### 1. **Home** (Default Landing Page)
- Welcome message
- Model performance metrics
- Accuracy comparison chart across 6 algorithms

### 2. **EDA** (Exploratory Data Analysis)
Three sub-sections:
- **Univariate**: Single variable distributions
- **Bivariate**: Relationship between two variables
- **Multivariate**: Multiple variable relationships and correlations

### 3. **Predictions** (Make Predictions)
- Interactive form to input customer details
- Real-time prediction results
- Confidence scores
- Model comparison statistics

### 4. **Dataset** (View Data)
- Browse the raw dataset
- View statistics
- Sort and filter data
- Download as CSV

## 🎮 How to Use the App

### Making a Prediction
1. Click on **"Predictions"** in the sidebar
2. Fill in the customer details:
   - Age: Select customer's age
   - City Tier: Choose 1, 2, or 3
   - Continue filling all required fields
3. Click **"🔮 Predict Customer Purchase"** button
4. View the prediction result and confidence scores

### Exploring the Data
1. Click on **"EDA"** in the sidebar
2. Choose analysis type:
   - **Univariate**: Individual variable distributions
   - **Bivariate**: Pair-wise relationships
   - **Multivariate**: Complex relationships
3. Interactive charts will display automatically

### Viewing Dataset
1. Click on **"Dataset"** in the sidebar
2. View key statistics at the top
3. Adjust number of rows to display
4. Sort by any column
5. View detailed statistics
6. Download the data if needed

## ⚙️ System Requirements

- **Python**: 3.8 or higher
- **RAM**: 2GB minimum (4GB recommended)
- **Storage**: 500MB for dependencies
- **OS**: Windows, macOS, or Linux

## 📦 What's Installed

The following packages are included:
- **Streamlit** - Web app framework
- **Pandas** - Data manipulation
- **NumPy** - Numerical computing
- **Matplotlib** - Plotting
- **Seaborn** - Statistical visualization
- **Scikit-learn** - Machine learning
- **Joblib** - Model utilities

## 🔄 Refresh & Restart

### To Reload the App
- Press **R** in the terminal while the app is running
- Or press **Ctrl+Shift+R** in the browser

### To Restart the Server
- Press **Ctrl+C** in the terminal
- Run `streamlit run app.py` or `python run_app.py` again

## 🛑 Stopping the App

### To Stop the Application
1. Press **Ctrl+C** in the PowerShell/Command Prompt window
2. The message `Keyboard interrupt received` will appear
3. The server will stop

## 🆘 Common Issues & Solutions

### Issue: "ModuleNotFoundError: No module named 'streamlit'"
**Solution**: Install packages again:
```
pip install -r requirements.txt
```

### Issue: Port 8501 is already in use
**Solution**: Run on a different port
```
streamlit run app.py --server.port 8502
```

### Issue: "File not found: Traval_output.csv"
**Solution**: Ensure the CSV file is in the same folder as `app.py`

### Issue: App is very slow
**Solution**:
- Close other applications
- Clear browser cache
- Reduce dataset size (if needed)
- Use less data-heavy visualizations

### Issue: Charts not displaying
**Solution**:
- Refresh the browser (F5)
- Clear browser cache (Ctrl+Shift+Delete)
- Restart the Streamlit app

## 📊 Data Files Needed

Make sure these files are in the project folder:
- ✅ `Traval_output.csv` - Processed dataset
- ✅ `travel_dataset.csv` - Original dataset
- ✅ `app.py` - Main application
- ✅ `model_helper.py` - ML helper module

## 📝 Configuration

### Change Port
```
streamlit run app.py --server.port 8080
```

### Enable Browser Notifications
```
streamlit run app.py --logger.level=debug
```

### Run Headless (No Browser)
```
streamlit run app.py --server.headless true
```

## 🔍 Verifying Installation

To verify everything is installed correctly:

1. Open PowerShell
2. Navigate to the project folder
3. Run this command:
   ```
   python -c "import streamlit; import pandas; import sklearn; print('✓ All packages installed successfully!')"
   ```

You should see: `✓ All packages installed successfully!`

## 🎯 First Steps

1. **Run the app** using one of the methods above
2. **Explore Home Page** to see model performance
3. **Go to EDA** section to understand the data
4. **Make Predictions** with sample customer data
5. **View Dataset** to browse the actual data

## 🚀 Next Steps

After getting familiar with the app:
- Analyze the prediction patterns
- Check which features matter most
- Review model accuracy scores
- Export prediction results for business use

## 📞 Help & Documentation

- Full README: `README.md`
- This guide: `GETTING_STARTED.md`
- Original notebooks: `EDA for Tourism.ipynb` and `ML_PRED.ipynb`
- Requirements: `requirements.txt`

## ✅ Checklist

Before start using the app, verify:
- [ ] Python 3.8+ installed
- [ ] Virtual environment activated (if using one)
- [ ] All packages from `requirements.txt` installed
- [ ] `Traval_output.csv` file exists
- [ ] `app.py` file exists
- [ ] `model_helper.py` file exists

## 🎉 You're Ready!

Everything is set up. You can now:
1. Run the app
2. Make predictions
3. Explore the data
4. Share insights with stakeholders

Enjoy using the Travel Wellness Package Prediction System! 🌍✈️

---

**Questions?** Check the Troubleshooting section above or review the README.md file.
