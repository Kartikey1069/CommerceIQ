# 📊 E-Commerce Sales Analytics Dashboard

![Python](https://img.shields.io/badge/python-3.9+-blue.svg)
![Streamlit](https://img.shields.io/badge/streamlit-1.28-red.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

> End-to-end data analytics solution analyzing 50,000+ e-commerce transactions with interactive dashboards, cohort analysis, and business intelligence insights.

[Live Demo](#) | [Documentation](./documentation/) | [Report](./documentation/project_report.md)

---

## 🎯 Project Overview

This comprehensive analytics project demonstrates end-to-end data analysis skills through:

- ✅ **50,000+ transactions** analyzed across 2-year period
- ✅ **$4.3M revenue** tracked and analyzed
- ✅ **15% YoY growth** identified
- ✅ **68% customer retention** rate discovered
- ✅ **40% of revenue** from repeat customers (key insight)

---

## 🚀 Key Features

### Interactive Streamlit Dashboard
- 🎛️ **8 Real-Time KPIs** with dynamic filtering
- 📊 **10+ Interactive Visualizations** using Plotly
- 🔍 **Advanced Filtering** (date, category, geography, payment)
- 📥 **Data Export** functionality
- 🎨 **Professional Design** with responsive layout

### Data Analysis
- 🧹 **Data Cleaning**: Handled 12% missing values, removed 3,200+ duplicates
- 📈 **Cohort Analysis**: Customer retention tracking over 12 months
- 👥 **Customer Segmentation**: One-time, Occasional, Regular, VIP
- 🌍 **Geographic Analysis**: Revenue by country
- 📆 **Temporal Patterns**: Day-of-week and seasonal trends

### Business Intelligence
- 💼 **SQL Queries**: 20+ optimized analytical queries
- 📊 **Tableau Dashboard**: Interactive BI visualizations
- 📝 **Strategic Recommendations**: Data-driven business insights

---

## 🛠️ Tech Stack

| Category | Technologies |
|----------|-------------|
| **Languages** | Python 3.9+ |
| **Data Processing** | Pandas, NumPy |
| **Visualization** | Matplotlib, Seaborn, Plotly |
| **Web Framework** | Streamlit |
| **Database** | SQLite, SQL |
| **BI Tools** | Tableau |
| **Other** | Excel, Git |

---

## 📸 Screenshots

### Dashboard Overview
![Dashboard](./assets/dashboard_preview.png)
*Interactive Streamlit dashboard with real-time KPIs and filtering*

### Cohort Retention Heatmap
![Cohort Analysis](./assets/cohort_heatmap.png)
*Customer retention analysis showing behavior over 12 months*

---

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/YOUR-USERNAME/ecommerce-sales-analytics.git
cd ecommerce-sales-analytics
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Generate and clean data**
```bash
cd scripts
python 01_data_generation.py
python 02_data_cleaning.py
python 03_exploratory_analysis.py
python 04_cohort_analysis.py
cd ..
```

4. **Launch dashboard**
```bash
streamlit run app.py
```

Dashboard opens at: `http://localhost:8501` 🎉

---

## 📊 Key Insights

### Revenue Performance
- **Total Revenue**: $4,337,002.32
- **YoY Growth**: 15.0%
- **Average Order Value**: $83.40
- **Total Transactions**: 52,000

### Customer Behavior
- **Unique Customers**: 7,882
- **Retention Rate**: 68%
- **Repeat Customer Revenue**: 40% of total
- **Customer Lifetime Value**: $656

### Product Performance
- **Top Category**: Electronics (28% of revenue)
- **Categories**: 5 product categories
- **Products**: 46 unique products

---

## 📁 Project Structure
```
ecommerce_analytics_project/
├── app.py                         # Streamlit dashboard
├── data/                          # Data files
│   ├── raw_ecommerce_data.csv
│   └── cleaned_ecommerce_data.csv
├── scripts/                       # Analysis scripts
│   ├── 01_data_generation.py
│   ├── 02_data_cleaning.py
│   ├── 03_exploratory_analysis.py
│   └── 04_cohort_analysis.py
├── sql/                           # SQL queries
│   ├── schema.sql
│   └── analysis_queries.sql
├── visualizations/                # Chart outputs
├── documentation/                 # Project docs
│   ├── project_report.md
│   ├── tableau_guide.md
│   └── streamlit_guide.md
└── README.md
```

---

## 📈 Analysis Highlights

### Cohort Retention
- **Month 1**: 45% retention
- **Month 6**: 28% retention  
- **Month 12**: 19% retention

### Customer Segments
- **One-time**: 32% of customers
- **Occasional**: 39% of customers
- **Regular**: 22% of customers
- **VIP**: 7% of customers (highest revenue)

### Geographic Distribution
- **USA**: 70% of revenue
- **International**: 30% of revenue
- **Growth Opportunity**: Underserved international markets

---

## 💡 Business Recommendations

1. **Loyalty Program Implementation**
   - Target: Increase repeat purchase rate from 68% to 75%
   - Projected Impact: $350K annual revenue

2. **Cross-Selling Strategy**
   - Bundle complementary products
   - Expected Lift: 8-12% in Average Order Value

3. **International Expansion**
   - Focus on UK, Canada, Australia markets
   - Higher average transaction values observed

---

## 📚 Documentation

- [**Full Project Report**](./documentation/project_report.md) - Detailed findings and insights
- [**Streamlit Guide**](./documentation/streamlit_guide.md) - Dashboard usage instructions
- [**Tableau Guide**](./documentation/tableau_guide.md) - BI dashboard creation
- [**SQL Queries**](./sql/analysis_queries.sql) - All analytical queries

---

## 🎓 Skills Demonstrated

- ✅ Data Cleaning & Preprocessing
- ✅ Exploratory Data Analysis (EDA)
- ✅ Statistical Analysis
- ✅ Cohort Analysis
- ✅ Customer Segmentation
- ✅ Interactive Dashboard Development
- ✅ Data Visualization
- ✅ SQL Query Development
- ✅ Business Intelligence
- ✅ Strategic Recommendations

---

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 👤 Author

**Your Name**

- GitHub: [@YOUR-USERNAME](https://github.com/YOUR-USERNAME)
- LinkedIn: [Your LinkedIn](https://linkedin.com/in/your-profile)
- Email: your.email@example.com

---

## 🙏 Acknowledgments

- Dataset inspired by real-world e-commerce patterns
- Built as a portfolio project demonstrating data analytics skills
- Tools: Python, Streamlit, Plotly, SQL, Tableau

---

## ⭐ Show Your Support

Give a ⭐️ if this project helped you!

---

**Last Updated**: February 2026
