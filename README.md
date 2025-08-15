# SCT_DS_TrackCode_Task03 - Bank Marketing Data Analysis

## 📌 Overview
This project analyzes the **Bank Marketing Dataset**, which contains information about clients contacted during a marketing campaign of a Portuguese banking institution.  
The goal is to clean the dataset, perform exploratory data analysis (EDA), and uncover patterns influencing whether a client subscribes to a term deposit.

---

## 📂 Dataset
The dataset used is **bank.csv**, containing details such as:
- `age`
- `job`
- `marital`
- `education`
- `default`
- `balance`
- `housing`
- `loan`
- `contact`
- `day`
- `month`
- `duration`
- `campaign`
- `pdays`
- `previous`
- `poutcome`
- `y` (Target: Yes/No)

---

## ⚙️ Steps Performed
1. **Data Cleaning**
   - Checked for missing values
   - Removed duplicates
   - Converted categorical columns to lowercase for consistency
   - Encoded target variable (`y`) as binary: Yes = 1, No = 0

2. **Exploratory Data Analysis (EDA)**
   - Target distribution (Yes/No subscriptions)
   - Age distribution of clients
   - Subscription rate by job type
   - Relationship between account balance and subscription
   - Month-wise subscription trends

3. **Visualization**
   - Used **Seaborn** & **Matplotlib**
   - Bar plots, histograms, and count plots for insights

---

## 📊 Key Visuals
- **Subscription Count**
- **Subscription by Job**
- **Age Distribution**
- **Month vs Subscription**
- **Balance Distribution**

---

## 📦 Requirements
```bash
pip install pandas numpy matplotlib seaborn
