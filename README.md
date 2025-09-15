# 🛒 Sales Forecasting App (H&M Dataset)

This project is a **Flask-based web application** that predicts future **sales trends** using historical transaction data.  
It supports uploading datasets, performing data cleaning, generating forecasts, and visualizing sales trends with interactive charts.

---

## 🚀 Features
- Upload your own sales dataset (CSV/Excel).  
- Automated data cleaning and preprocessing.  
- Sales forecasting using time series models (Prophet, ARIMA, etc.).  
- Visualization of trends, comparisons, and forecast accuracy.  
- User-friendly web interface built with Flask.  

---

## 🛠 Tech Stack
- **Backend:** Python, Flask  
- **Data Handling:** Pandas, NumPy  
- **Forecasting Models:** Prophet, ARIMA  
- **Visualization:** Matplotlib, Plotly  
- **Frontend:** HTML (Flask Jinja2 templates)  
- **Dataset:** H&M Transactions Dataset (2024)  

---

## 📂 Project Structure


sales_forecasting_app_HM/
├── app.py # Main Flask app
├── cleaned_sales_data.csv # Processed dataset
├── final_sales_forecast.xls # Forecast results
├── jupyterPart.ipynb # Notebook for EDA & forecasting
├── Raw Data/ # Original dataset
├── static/ # Forecast & EDA plots
├── Templates/ # HTML templates
│ ├── index.html # Homepage (EDA & Forecast results)
│ ├── upload.html # Upload dataset page
└── uploads/ # User uploaded datasets


---

## ⚙️ Installation & Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/your-username/sales_forecasting_app_HM.git
   cd sales_forecasting_app_HM


2.Create a virtual environment

python -m venv venv
source venv/bin/activate   # On Linux/Mac
venv\Scripts\activate      # On Windows


3.Install dependencies

pip install -r requirements.txt


4.If requirements.txt is missing, manually install:

pip install flask pandas numpy matplotlib plotly prophet statsmodels


5.Run the Flask app

python app.py


6.Access in browser

http://127.0.0.1:5000/

---

🎯 Usage

Upload a CSV/Excel file of sales data.

View EDA results (sales trends, seasonal patterns).

Generate and compare forecasts using different models.

Download cleaned and forecasted datasets.

---

📊 Example Forecast Visualizations

Sales trend analysis

Historic model fit

Forecast vs actual comparison

Prophet forecast components

(Screenshots will appear here once added to the repo)

---

📌 Future Improvements

Add support for multiple forecasting models with user selection.

Deploy app to Heroku / AWS / PythonAnywhere.

Improve UI with Bootstrap/Tailwind.

Add authentication for multiple users.

---

📝 License

This project is licensed under the MIT License – feel free to use and modify.