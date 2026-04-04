# ===================================================================
# Imports
# ===================================================================

# Operations 
# =================================================================
import pandas as pd
import numpy as np 
import os 
from pathlib import Path
import sys

# Visualisations
# ==============================a=====================================
import matplotlib.pyplot as plt
import plotly.express as px
import plotly.graph_objects as go

# ===================================================================
# Directories
# ===================================================================
SRC_DIR = Path.cwd()                # Py scripts directory This directory
REPO_ROOT = SRC_DIR.parents[0]      # Repo Root
DATA_DIR = REPO_ROOT / 'data'       # Data directory
DATA_CLEAN_DIR = DATA_DIR / 'clean' # Clean data directory
DATA_CLEAN_DIR.mkdir(exist_ok=True)
NB_DIR = REPO_ROOT / 'notebooks'    # Notebook / 
OUTPUTS_DIR = REPO_ROOT / 'outputs' # Figure outputs directory

if str(REPO_ROOT) not in sys.path:  # Append repo root to home path
    sys.path.insert(0, str(REPO_ROOT))


# ===================================================================
# Custom Functions
# ===================================================================

# Custom Ploty Line Chart 
# =================================================================
def plotly_line_chart(
        title: str,
        df: pd.DataFrame,
        y: str) -> None:
    ''' 
    Display a styled Plotly line chart from a DataFrame.

    Args:
        title (str): Chart title displayed at the top centre.
        df (pd.DataFrame): DataFrame containing at least a 'Date' column
                           and the column referenced by `y`.
        y (str): Column name to plot on the y-axis.

    Returns:
        None: Renders the chart inline (fig.show()).

    Example:
        plotly_line_chart("Daily Demand", df=clean_data, y="Demand Forecast")
    '''
    
    fig = px.line(
        df, 
        x = 'Date',
        y = y,
        labels={'Day':'Date'})
    fig.update_layout(template="simple_white", font=dict(size=18), title_text=title,
                      width=650, title_x=0.5, height=400)
    
        # Save to OUTPUTS_DIR
    safe_title = title.replace(" ", "_").replace("/", "-")
    html_output_path = OUTPUTS_DIR / f"{safe_title}.html"
    png_output_path = OUTPUTS_DIR / f"{safe_title}.png"
    fig.write_html(str(html_output_path))
    fig.write_image(str(png_output_path))
    print(f"Saved to: {str(OUTPUTS_DIR)}")

    return fig.show()





# Plot ARIMA Predictions 
# =================================================================
def plot_forecasts(train, test, forecast, title: str) -> None:
    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=train.index,
        y=train.values,
        name='Train'
    ))

    fig.add_trace(go.Scatter(
        x=test.index,
        y=test.values,
        name='Test'
    ))

    fig.add_trace(go.Scatter(
        x=forecast.index,
        y=forecast.values,
        name='Forecast'
    ))

    fig.update_layout(
        template="simple_white",
        font=dict(size=18),
        title_text=title,
        width=850,
        height=450,
        title_x=0.5,
        xaxis_title='Date',
        yaxis_title='Demand Forecast'
    )

    # Save to OUTPUTS_DIR
    safe_title = title.replace(" ", "_").replace("/", "-")
    html_output_path = OUTPUTS_DIR / f"{safe_title}.html"
    png_output_path = OUTPUTS_DIR / f"{safe_title}.png"
    fig.write_html(str(html_output_path))
    fig.write_image(str(png_output_path))
    print(f"Saved to: {str(OUTPUTS_DIR)}")

    fig.show()

