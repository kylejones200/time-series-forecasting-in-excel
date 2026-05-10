# Description: Short example for Time Series Forecasting in Excel.



from datetime import datetime, timedelta
from statsmodels.tsa.holtwinters import ExponentialSmoothing
import logging
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

logger = logging.getLogger(__name__)
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)


"""
Time Series Analysis in Python (Equivalent to Excel Methods)
This demonstrates the same concepts you can do in Excel, but programmatically.
"""


def generate_sample_data():
    """Generate sample monthly sales data."""
    dates = pd.date_range(start='2023-01-01', end='2024-12-31', freq='MS')
    np.random.seed(42)
    
    # Create trend + seasonality + noise
    trend = np.linspace(100, 300, len(dates))
    seasonal = 20 * np.sin(2 * np.pi * np.arange(len(dates)) / 12)
    noise = np.random.normal(0, 10, len(dates))
    
    sales = trend + seasonal + noise
    sales = np.maximum(sales, 50)  # Ensure positive values
    
    df = pd.DataFrame({
        'Month': dates,
        'Sales': sales
    })
    
    return df


def calculate_moving_average(df, window=3):
    """Calculate moving average (equivalent to Excel's AVERAGE function)."""
    df['Moving_Average'] = df['Sales'].rolling(window=window, center=False).mean()
    return df


def excel_trend_function(y_values, x_values, new_x_values):
    """
    Equivalent to Excel's TREND function.
    Fits linear trend and predicts for new x values.
    """
    from sklearn.linear_model import LinearRegression
    
    # Reshape for sklearn
    X = np.array(x_values).reshape(-1, 1)
    y = np.array(y_values)
    X_new = np.array(new_x_values).reshape(-1, 1)
    
    # Fit linear model
    model = LinearRegression()
    model.fit(X, y)
    
    # Predict
    predictions = model.predict(X_new)
    
    return predictions


def exponential_smoothing_forecast(df, alpha=0.2, periods=12):
    """
    Exponential smoothing forecast (equivalent to Excel's Forecast Sheet).
    """
    # Fit exponential smoothing model
    model = ExponentialSmoothing(
        df['Sales'],
        trend='add',
        seasonal='add',
        seasonal_periods=12
    )
    fitted_model = model.fit()
    
    # Forecast
    forecast = fitted_model.forecast(steps=periods)
    
    return forecast, fitted_model


def visualize_results(df, forecast=None, plot: bool = False):
    """Create visualizations similar to Excel charts."""
    if plot:
        fig, axes = plt.subplots(2, 1, figsize=(12, 10))
    
    # Original data with moving average
        axes[0].plot(df['Month'], df['Sales'], 'o-', label='Sales', linewidth=2)
        if 'Moving_Average' in df.columns:
            axes[0].plot(df['Month'], df['Moving_Average'], '--', 
                        label='3-Month Moving Average', linewidth=2)
        axes[0].set_title('Sales Time Series with Moving Average', fontsize=14)
        axes[0].set_xlabel('Month', fontsize=12)
        axes[0].set_ylabel('Sales', fontsize=12)
        axes[0].legend()
        # Forecast if provided
        if forecast is not None:
            forecast_dates = pd.date_range(
                start=df['Month'].max() + timedelta(days=30),
                periods=len(forecast),
                freq='MS'
            )
            axes[1].plot(df['Month'], df['Sales'], 'o-', label='Historical', linewidth=2)
            axes[1].plot(forecast_dates, forecast, 's-', label='Forecast', linewidth=2)
            axes[1].set_title('Sales Forecast (Exponential Smoothing)', fontsize=14)
            axes[1].set_xlabel('Month', fontsize=12)
            axes[1].set_ylabel('Sales', fontsize=12)
            axes[1].legend()
            plt.tight_layout()
        plt.savefig('excel_equivalent_analysis.png', dpi=300)
        plt.close()


def main():
    """Run complete example."""
    logger.info("=" * 60)
    logger.info("Time Series Analysis: Excel Equivalent in Python")
    logger.info("=" * 60)
    
    # Generate data
    logger.info("\n1. Generating sample data...")
    df = generate_sample_data()
    logger.info(f"   Generated {len(df)} months of data")
    logger.info(f"   Sales range: ${df['Sales'].min():.0f} - ${df['Sales'].max():.0f}")
    
    # Moving average
    logger.info("\n2. Calculating moving average...")
    df = calculate_moving_average(df, window=3)
    logger.info(f"   First moving average value: ${df['Moving_Average'].iloc[2]:.2f}")
    
    # Trend analysis
    logger.info("\n3. Performing trend analysis...")
    x_values = np.arange(len(df))
    y_values = df['Sales'].values
    future_months = np.arange(len(df), len(df) + 6)
    trend_predictions = excel_trend_function(y_values, x_values, future_months)
    logger.info(f"   Trend forecast for next 6 months:")
    for i, pred in enumerate(trend_predictions, 1):
        logger.info(f"     Month {i}: ${pred:.2f}")
    
    # Exponential smoothing forecast
    logger.info("\n4. Creating exponential smoothing forecast...")
    forecast, model = exponential_smoothing_forecast(df, alpha=0.2, periods=12)
    logger.info(f"   Forecast for next 12 months:")
    for i, val in enumerate(forecast[:6], 1):
        logger.info(f"     Month {i}: ${val:.2f}")
    
    # Visualize
    logger.info("\n5. Creating visualizations...")
    visualize_results(df, forecast)
    logger.info("   Saved visualization to 'excel_equivalent_analysis.png'")
    
    logger.info("\n" + "=" * 60)
    logger.info("Analysis completed!")
    logger.info("=" * 60)
    logger.info("\nNote: This Python implementation demonstrates the same concepts")
    logger.info("you can perform in Excel, but with programmatic control and")
    logger.info("advanced capabilities for larger datasets.")


if __name__ == "__main__":
    main()
