# plotly_wind.py

import plotly.express as px
import plotly.data as pldata
import pandas as pd

# Load the wind dataset
df = pldata.wind(return_type='pandas')

# Print first and last 10 rows
print("First 10 rows:")
print(df.head(10))
print("\nLast 10 rows:")
print(df.tail(10))

# Clean the 'strength' column

# Remove any non-numeric characters (like commas) and convert to float
df['strength'] = df['strength'].astype(str).str.replace(r'[^0-9.]', '', regex=True)
df['strength'] = df['strength'].astype(float)

# Create interactive scatter plot
fig = px.scatter(
    df,
    x='strength',
    y='frequency',
    color='direction',
    title='Wind Strength vs Frequency',
    labels={'strength': 'Wind Strength', 'frequency': 'Frequency', 'direction': 'Wind Direction'},
    hover_data=['strength', 'frequency', 'direction']
)

# Save to HTML
fig.write_html("wind.html")
print("Plot saved as wind.html")

# Optional: display in browser
fig.show()
