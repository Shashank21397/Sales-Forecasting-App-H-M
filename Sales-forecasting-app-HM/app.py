from flask import Flask, render_template, request, redirect, url_for
import os
import pandas as pd
from prophet import Prophet
import plotly.graph_objs as go
from statsmodels.tsa.arima.model import ARIMA
import warnings

warnings.filterwarnings("ignore")

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'
uploaded_df = None

if not os.path.exists(app.config['UPLOAD_FOLDER']):
    os.makedirs(app.config['UPLOAD_FOLDER'])


@app.route('/', methods=['GET', 'POST'])
def upload_file():
    global uploaded_df
    if request.method == 'POST':
        file = request.files['file']
        if file:
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
            file.save(filepath)

            df = pd.read_csv(filepath)
            df.columns = [c.strip() for c in df.columns]
            # Expecting "Order Date" and "Sales"
            df['Order Date'] = pd.to_datetime(df['Order Date'])
            df = df.groupby('Order Date')['Sales'].sum().reset_index()
            df.rename(columns={'Order Date': 'ds', 'Sales': 'y'}, inplace=True)
            uploaded_df = df
            return redirect(url_for('dashboard'))
    return render_template('upload.html')


@app.route('/dashboard', methods=['GET', 'POST'])
def dashboard():
    global uploaded_df
    chartJSON_left = None
    chartJSON_right = None

    if uploaded_df is None:
        return redirect(url_for('upload_file'))

    chosen_model = None
    months_ahead = None

    if request.method == 'POST':
        chosen_model = request.form.get('model_choice')
        months_ahead = request.form.get('months_ahead')

        # Left chart (historic + chosen model)
        fig_left = go.Figure()

        # Historic sales
        fig_left.add_trace(go.Scatter(
            x=uploaded_df['ds'],
            y=uploaded_df['y'],
            mode='lines',
            name='Historic Sales',
            line=dict(color='white', width=3)
        ))

        if chosen_model == 'prophet':
            m = Prophet()
            m.fit(uploaded_df)
            future = m.make_future_dataframe(periods=0, freq='M')
            forecast = m.predict(future)
            fig_left.add_trace(go.Scatter(
                x=forecast['ds'],
                y=forecast['yhat'],
                mode='lines',
                name='Prophet Forecast',
                line=dict(color='#00FFFF', width=2)
            ))

        elif chosen_model == 'arima':
            model = ARIMA(uploaded_df['y'], order=(5, 1, 0))
            model_fit = model.fit()
            pred = model_fit.predict(start=0, end=len(uploaded_df)-1)
            fig_left.add_trace(go.Scatter(
                x=uploaded_df['ds'],
                y=pred,
                mode='lines',
                name='ARIMA Forecast',
                line=dict(color='#FFD700', width=2)
            ))

        fig_left.update_layout(
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            font=dict(color='white'),
            title=" Sales Data"
        )
        chartJSON_left = fig_left.to_html(full_html=False)

        # Right chart (future forecast up to 2026)
        if months_ahead:
            months_ahead = min(int(months_ahead), 100)
            last_date = uploaded_df['ds'].max()
            max_allowed = pd.to_datetime('2026-12-31')
            if last_date + pd.DateOffset(months=months_ahead) > max_allowed:
                months_ahead = ((max_allowed.year - last_date.year) * 12 +
                                (max_allowed.month - last_date.month))

            fig_right = go.Figure()

            # Prophet
            m = Prophet()
            m.fit(uploaded_df)
            future = m.make_future_dataframe(periods=months_ahead, freq='M')
            forecast = m.predict(future)
            fig_right.add_trace(go.Scatter(
                x=uploaded_df['ds'],
                y=uploaded_df['y'],
                mode='lines',
                name='Historic Sales',
                line=dict(color='white', width=3)
            ))
            fig_right.add_trace(go.Scatter(
                x=forecast['ds'],
                y=forecast['yhat'],
                mode='lines',
                name='Prophet Forecast',
                line=dict(color='#00FFFF', width=2)
            ))

            # ARIMA
            model = ARIMA(uploaded_df['y'], order=(5, 1, 0))
            model_fit = model.fit()
            pred = model_fit.predict(start=0, end=len(uploaded_df)+months_ahead-1)
            future_dates = pd.date_range(start=uploaded_df['ds'].min(),
                                         periods=len(pred), freq='M')
            fig_right.add_trace(go.Scatter(
                x=future_dates,
                y=pred,
                mode='lines',
                name='ARIMA Forecast',
                line=dict(color='#FFD700', width=2)
            ))

            fig_right.update_layout(
                plot_bgcolor='rgba(0,0,0,0)',
                paper_bgcolor='rgba(0,0,0,0)',
                font=dict(color='white'),
                title=f" Future Prediction "
            )
            chartJSON_right = fig_right.to_html(full_html=False)

    return render_template('index.html',
                           chart_left=chartJSON_left,
                           chart_right=chartJSON_right)


if __name__ == '__main__':
    app.run(debug=True)
