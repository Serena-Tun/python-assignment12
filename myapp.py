
from dash import Dash, dcc, html
from dash.dependencies import Input, Output
import plotly.express as px

# Initialize Dash app
app = Dash(__name__)
server = app.server  

# Load the dataset
df = px.data.gapminder()

# Get unique countries for dropdown
countries = df['country'].drop_duplicates().sort_values()

# Layout of the app
app.layout = html.Div([
    html.H1("GDP Per Capita Growth by Country"),
    dcc.Dropdown(
        id='country-dropdown',
        options=[{'label': c, 'value': c} for c in countries],
        value='Canada'  # default value
    ),
    dcc.Graph(id='gdp-growth')
])

# Callback to update graph based on dropdown
@app.callback(
    Output('gdp-growth', 'figure'),
    Input('country-dropdown', 'value')
)
def update_graph(selected_country):
    # Filter data for selected country
    filtered_df = df[df['country'] == selected_country]
    
    # Create line plot
    fig = px.line(
        filtered_df,
        x='year',
        y='gdpPercap',
        title=f'GDP Per Capita Growth for {selected_country}',
        markers=True
    )
    fig.update_layout(yaxis_title='GDP Per Capita', xaxis_title='Year')
    return fig

# Run the app
if __name__ == '__main__':
    app.run(debug=True)  