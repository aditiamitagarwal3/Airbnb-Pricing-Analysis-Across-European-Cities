# --- Import Libraries ---
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import folium
import subprocess
import os
import matplotlib.cm as cm
import matplotlib.colors as mcolors
from matplotlib.colors import LinearSegmentedColormap

# Get the directory of the current script
script_dir = os.path.dirname(os.path.abspath(__file__))

# --- Load City CSVs ---
Amsterdam = pd.read_csv("amsterdam.csv")
Athens = pd.read_csv("athens.csv")
Barcelona = pd.read_csv("barcelona.csv")
Berlin = pd.read_csv("berlin.csv")
Budapest = pd.read_csv("budapest.csv")
Lisbon = pd.read_csv("lisbon.csv")
London = pd.read_csv("london.csv")
Paris = pd.read_csv("paris.csv")
Rome = pd.read_csv("rome.csv")
Vienna = pd.read_csv("vienna.csv")

# --- Combine all datasets ---
city_dfs = {
    "Amsterdam": Amsterdam,
    "Athens": Athens,
    "Barcelona": Barcelona,
    "Berlin": Berlin,
    "Budapest": Budapest,
    "Lisbon": Lisbon,
    "London": London,
    "Paris": Paris,
    "Rome": Rome,
    "Vienna": Vienna
}

# Add city column and merge
for city, data in city_dfs.items():
    data['city'] = city

df = pd.concat(city_dfs.values(), ignore_index=True)
print(f"Combined dataset shape: {df.shape}")
print(df['city'].value_counts())

# --- Cleaning Function ---
def clean_data(df):
    before_shape = df.shape
    df = df.drop_duplicates()
    df = df.dropna(how='all')
    after_shape = df.shape
    print(f"Data cleaned: before {before_shape}, after {after_shape}")
    return df

# Apply cleaning to each city
for city, data in city_dfs.items():
    city_dfs[city] = clean_data(data)

# Recombine cleaned data
df = pd.concat(city_dfs.values(), ignore_index=True)
print(f"Combined dataset shape after cleaning: {df.shape}")
print(df['city'].value_counts())
print(df.columns)



# --- Define the 3 comparison cities ---
top_cities = ['Amsterdam', 'Athens', 'London']
df_top = df[df['city'].isin(top_cities)]
print(f"Selected comparison cities: {top_cities}")

# Consistent color map for these three cities
city_color_map = {
    'Amsterdam': '#4C78A8',  # Blue
    'Athens': '#F58518',     # Orange
    'London': '#54A24B'   # Green
}

# --- Clean and aggregate key metrics ---
city_stats = df_top.groupby('city').agg({
    'realSum': 'mean',
    'guest_satisfaction_overall': 'mean',
    'cleanliness_rating': 'mean'
}).reset_index()
fig = px.box(
    df,
    x='city',
    y='realSum',
    color='city',
    points='outliers',
    title='Airbnb Price Distribution Across European Cities',
    color_discrete_sequence=px.colors.qualitative.Dark24 # Changed to a high-contrast palette
)

fig.update_layout(
    template='plotly_white',
    showlegend=False,
    title_font=dict(size=22, family='Arial'),
    xaxis_title="City",
    yaxis_title="Price (USD)",
    xaxis_tickangle=-45,
    margin=dict(l=10, r=10, t=60, b=40),
)
# Setting a consistent range to show the main distribution without extreme outliers
fig.update_yaxes(range=[0, 750], showgrid=True)
fig.show(config={'responsive': True})

# Sort by average price for consistent subplot ordering
city_stats = city_stats.sort_values(by='realSum', ascending=False)
bar_colors = [city_color_map[city] for city in city_stats['city']]

# --- Subplots for main comparison ---
fig = make_subplots(
    rows=1, cols=3,
    subplot_titles=["Average Price (USD) 💰", "Cleanliness Rating ⭐", "Guest Satisfaction 😃"]
)

# 1️⃣ Average Price
fig.add_trace(
    go.Bar(x=city_stats['city'], y=city_stats['realSum'],
           marker_color=bar_colors, name='Average Price'),
    row=1, col=1
)

# 2️⃣ Cleanliness
fig.add_trace(
    go.Bar(x=city_stats['city'], y=city_stats['cleanliness_rating'],
           marker_color=bar_colors, name='Cleanliness'),
    row=1, col=2
)

# 3️⃣ Guest Satisfaction
fig.add_trace(
    go.Bar(x=city_stats['city'], y=city_stats['guest_satisfaction_overall'],
           marker_color=bar_colors, name='Guest Satisfaction'),
    row=1, col=3
)

fig.update_layout(
    title_text="Comparison of Amsterdam, Athens, and London Across Key Metrics",
    template='plotly_white',
    width=1200,
    height=500,
    showlegend=False,
    title_font=dict(size=22),
    font=dict(size=13)
)

fig.update_yaxes(range=[0, 600], row=1, col=1, title_text="Price (USD)")
fig.update_yaxes(range=[0, 10], row=1, col=2, title_text="Cleanliness (0–10)")
fig.update_yaxes(range=[0, 100], row=1, col=3, title_text="Guest Satisfaction (0–100)")

fig.show(config={'responsive': True})

# --- Scatterplot: Cleanliness vs Satisfaction ---
def categorize_satisfaction(x):
    return 'Excellent' if x > 75 else 'Good or Low'

def categorize_cleanliness(x):
    return 'Excellent' if x > 7 else 'Good or Low'

df_top.loc[:, 'satisfaction_level'] = df_top['guest_satisfaction_overall'].apply(categorize_satisfaction)
df_top.loc[:, 'cleanliness_level'] = df_top['cleanliness_rating'].apply(categorize_cleanliness)

color_map = {'Excellent': "#0E4B46", 'Good or Low': "#DC682E"}

fig = px.scatter(
    df_top,
    x='cleanliness_rating',
    y='guest_satisfaction_overall',
    color='satisfaction_level',
    color_discrete_map=color_map,
    facet_col='city',
    title='Guest Satisfaction vs Cleanliness Across Amsterdam, Athens, and London 📈',
    opacity=0.7,
    hover_data=['room_type', 'realSum']
)

fig.update_layout(
    template='plotly_white',
    title_font=dict(size=20),
    xaxis_title='Cleanliness Rating (0–10)',
    yaxis_title='Guest Satisfaction (0–100)',
    legend_title_text='Satisfaction Level'
)
fig.update_yaxes(range=[0, 100])
fig.update_xaxes(range=[0, 10])
fig.show(config={'responsive': True})

# --- Superhost Comparison ---
host_price = df_top.groupby(['city', 'host_is_superhost'])['realSum'].mean().reset_index()
host_price['Host Type'] = host_price['host_is_superhost'].map({True: 'Superhost', False: 'Regular Host'})

fig = px.bar(
    host_price,
    x='city',
    y='realSum',
    color='Host Type',
    barmode='group',
    title='💰 Average Airbnb Prices: Superhosts vs Regular Hosts',
    text=host_price['realSum'].round(0),
    color_discrete_map={'Superhost': '#33539E', 'Regular Host': '#75AADB'}
)
fig.update_traces(textposition='outside')
fig.update_layout(
    template='plotly_white',
    xaxis_title="City",
    yaxis_title="Average Price (USD)",
    legend_title_text="Host Type",
    title_font=dict(size=22),
    height=550
)
fig.show(config={'responsive': True})

# --- Business vs Personal Comparison ---
biz_price = df_top.groupby(['city', 'biz'])['realSum'].mean().reset_index()
biz_price['Listing Type'] = biz_price['biz'].map({1: 'Business', 0: 'Personal'})

fig = px.bar(
    biz_price,
    x='city',
    y='realSum',
    color='Listing Type',
    barmode='group',
    title='🏢 Average Airbnb Prices: Business vs Personal Listings',
    text=biz_price['realSum'].round(0),
    color_discrete_map={'Business': '#F18F01', 'Personal': '#C73E1D'}
)
fig.update_traces(textposition='outside')
fig.update_layout(
    template='plotly_white',
    xaxis_title="City",
    yaxis_title="Average Price (USD)",
    legend_title_text="Listing Type",
    title_font=dict(size=22),
    height=550
)
fig.show(config={'responsive': True})

# --- Combined Host & Business Type Distribution ---
df_top.loc[:, 'host_biz_combo'] = df_top.apply(
    lambda x: f"{'Superhost' if x['host_is_superhost'] else 'Regular'} - {'Business' if x['biz'] else 'Personal'}",
    axis=1
)

combo_color_map = {
    'Regular - Personal': '#A8A8A8',
    'Regular - Business': '#F4B34C',
    'Superhost - Personal': '#2E86AB',
    'Superhost - Business': '#D7385E'
}

max_y_range = df['realSum'].quantile(0.95) * 1.2

for city in top_cities:
    df_city = df_top[df_top['city'] == city]

    fig = px.violin(
        df_city,
        x='host_biz_combo',
        y='realSum',
        color='host_biz_combo',
        box=True,
        points=False,
        title=f'🏠 {city}: Price Distribution by Host & Business Type',
        category_orders={
            'host_biz_combo': [
                'Regular - Personal',
                'Regular - Business',
                'Superhost - Personal',
                'Superhost - Business'
            ]
        },
        color_discrete_map=combo_color_map
    )

    fig.update_layout(
        template='plotly_white',
        xaxis_title="Host & Listing Type",
        yaxis_title="Price (USD)",
        legend_title_text="Host & Listing Type",
        title_font=dict(size=22)
    )
    fig.update_yaxes(range=[0, max_y_range])
    fig.show(config={'responsive': True})

# Drop rows with missing lat or lng to avoid errors in map
df = df.dropna(subset=['lat', 'lng'])

# --- Maps Section ---
def haversine(lat1, lon1, lat2, lon2):
    """Calculate the great circle distance between two points on the earth (in km)."""
    R = 6371  # Earth's radius in km
    dlat = np.radians(lat2 - lat1)
    dlon = np.radians(lon2 - lon1)
    a = np.sin(dlat / 2)**2 + np.cos(np.radians(lat1)) * np.cos(np.radians(lat2)) * np.sin(dlon / 2)**2
    c = 2 * np.arctan2(np.sqrt(a), np.sqrt(1 - a))
    distance = R * c
    return distance

# Distance-based maps
distance_city_centers = {
    'Amsterdam': (52.37, 4.9),
    'Athens': (37.98, 23.73),
    'London': (51.5074, -0.1278)
}

distance_city_data = {
    'Amsterdam': Amsterdam,
    'Athens': Athens,
    'London': London
}

# Custom colormap: light green (close, light) to dark green, then quick to yellow, orange, red (far, dark)
colors = ['#90EE90', '#228B22', '#FFFF00', '#FFA500', '#FF0000']  # lightgreen, darkgreen, yellow, orange, red
positions = [0.0, 0.25, 0.35, 0.65, 1.0]  # Shorter green range, quicker to yellow
cmap = LinearSegmentedColormap.from_list('custom_gradient', list(zip(positions, colors)))

for city, (center_lat, center_lng) in distance_city_centers.items():
    df_city = distance_city_data[city]

    # Compute distances for normalization
    distances = []
    for _, row in df_city.iterrows():
        if pd.notna(row['lat']) and pd.notna(row['lng']):
            distance = haversine(row['lat'], row['lng'], center_lat, center_lng)
            distances.append(distance)

    if distances:
        max_dist = max(distances)
    else:
        max_dist = 10  # fallback

    # Normalize with cap for faster transitions
    effective_max = min(max_dist, 6)  
    norm = plt.Normalize(0, effective_max)

    # Create base map centered on the city
    m = folium.Map(location=[center_lat, center_lng], zoom_start=12)

    # Add points, color-graded by distance to center with gradient
    for _, row in df_city.iterrows():
        if pd.notna(row['lat']) and pd.notna(row['lng']):
            distance = haversine(row['lat'], row['lng'], center_lat, center_lng)
            # Normalize distance, cap at effective_max for faster transition
            norm_dist = min(distance / effective_max, 1.0)
            color_rgba = cmap(norm_dist)
            color = mcolors.to_hex(color_rgba)

            folium.CircleMarker(
                location=[row['lat'], row['lng']],
                radius=4,
                popup=f"Price: {row['realSum']}<br>Distance to center: {distance:.2f} km<br>Color indicates distance gradient",
                color=color,
                fill=True,
                fill_opacity=0.6
            ).add_to(m)

    # Save the map to an HTML file
    map_filename = f'airbnb_{city.lower()}_distance_map.html'
    m.save(os.path.join(script_dir, map_filename))
    print(f"{city} distance map saved as '{map_filename}'. Opening in web browser...")
    subprocess.call(['open', os.path.join(script_dir, map_filename)])

# City centers
city_centers = {
    'Amsterdam': (52.37, 4.9),
    'London': (51.5074, -0.1278),
    'Athens': (37.98, 23.73),
    'Barcelona': (41.3851, 2.1734),
    'Berlin': (52.5200, 13.4050),
    'Budapest': (47.4979, 19.0402),
    'Lisbon': (38.7223, -9.1393),
    'Paris': (48.8566, 2.3522),
    'Rome': (41.9028, 12.4964),
    'Vienna': (48.2082, 16.3738)
}

city_data = {
    'Amsterdam': Amsterdam,
    'London': London,
    'Athens': Athens,
    'Barcelona': Barcelona,
    'Berlin': Berlin,
    'Budapest': Budapest,
    'Lisbon': Lisbon,
    'Paris': Paris,
    'Rome': Rome,
    'Vienna': Vienna
}

# Compute combined average and global min/max for fixed scale
combined_df = pd.concat(city_data.values())
average_price = combined_df['realSum'].mean()
min_price = combined_df['realSum'].min()
max_price = combined_df['realSum'].max()
effective_max = min(max_price, 1000)

# Custom colormap: light green (close, light) to dark green, then quick to yellow, orange, red (far, dark)
colors = ['#90EE90', '#228B22', '#FFFF00', '#FFA500', '#FF0000']  # lightgreen, darkgreen, yellow, orange, red
positions = [0.0, 0.25, 0.35, 0.65, 1.0]  # Shorter green range, quicker to yellow
cmap = LinearSegmentedColormap.from_list('custom_gradient', list(zip(positions, colors)))

for city in ['Amsterdam', 'London', 'Athens']:
    center_lat, center_lng = city_centers[city]
    df_city = city_data[city]

    # Use global normalization for fixed scale
    norm = plt.Normalize(min_price, effective_max)

    # Create base map centered on the city
    m = folium.Map(location=[center_lat, center_lng], zoom_start=12)

    # Add points, color-graded by price with gradient
    for _, row in df_city.iterrows():
        if pd.notna(row['lat']) and pd.notna(row['lng']) and pd.notna(row['realSum']):
            price = row['realSum']
            # Normalize price using global scale
            norm_price = norm(price)
            norm_price = max(0, min(norm_price, 1.0))  # Clamp to [0,1]
            color_rgba = cmap(norm_price)
            color = mcolors.to_hex(color_rgba)

            folium.CircleMarker(
                location=[row['lat'], row['lng']],
                radius=4,
                popup=f"Price: {price:.2f} USD<br>Avg Price (10 cities): {average_price:.2f} USD<br>Color indicates price level (cheaper=green, expensive=red)",
                color=color,
                fill=True,
                fill_opacity=0.6
            ).add_to(m)

    # Save the map to an HTML file
    map_filename = f'airbnb_{city.lower()}_map.html'
    m.save(os.path.join(script_dir, map_filename))
    print(f"{city} map saved as '{map_filename}'. Opening in web browser...")
    subprocess.call(['open', os.path.join(script_dir, map_filename)])

# Create Europe-wide map with all 10 cities
# Calculate center of Europe
lats = [lat for lat, lng in city_centers.values()]
lngs = [lng for lat, lng in city_centers.values()]
center_lat = np.mean(lats)
center_lng = np.mean(lngs)

# Create base map centered on Europe
m_europe = folium.Map(location=[center_lat, center_lng], zoom_start=5)

# Define distinct colors for each city
city_colors = {
    'Amsterdam': 'blue',
    'Athens': 'green',
    'Barcelona': 'red',
    'Berlin': 'purple',
    'Budapest': 'orange',
    'Lisbon': 'pink',
    'London': 'black',
    'Paris': 'cyan',
    'Rome': 'magenta',
    'Vienna': 'lime'
}

# Add points from all cities with distinct city colors
for city, df_city in city_data.items():
    color = city_colors[city]
    for _, row in df_city.iterrows():
        if pd.notna(row['lat']) and pd.notna(row['lng']) and pd.notna(row['realSum']):
            price = row['realSum']

            folium.CircleMarker(
                location=[row['lat'], row['lng']],
                radius=8,
                popup=f"City: {city}<br>Price: {price:.2f} USD<br>Avg Price (10 cities): {average_price:.2f} USD",
                color=color,
                fill=True,
                fill_color=color,
                fill_opacity=1.0
            ).add_to(m_europe)

# Save the Europe map to an HTML file
map_filename_europe = 'airbnb_europe_map.html'
m_europe.save(os.path.join(script_dir, map_filename_europe))
print(f"Europe map saved as '{map_filename_europe}'. Opening in web browser...")
subprocess.call(['open', os.path.join(script_dir, map_filename_europe)])

# --- FacetGrid by City ---
g = sns.lmplot(
    data=df[df['city'].isin(['Amsterdam', 'London', 'Athens'])].dropna(subset=['realSum', 'metro_dist']),
    x='metro_dist', y='realSum',
    hue='city',
    col='city',
    col_wrap=3,
    scatter_kws={'alpha':0.3, 's':30},
    line_kws={'color':'black'},
    height=4,
    aspect=1.1
)

# Set y-axis limit to 4000
for ax in g.axes.flat:
    ax.set_ylim(0, 4000)

# Styling
g.set_titles("{col_name}")
g.set_axis_labels("Distance to Metro (m)", "Price (USD)")
plt.suptitle("Effect of Metro Distance on Airbnb Prices (Amsterdam, London, Athens)", y=1.05, fontsize=14)
plt.tight_layout()
plt.show()

# Create cumulative animated box plot
cities_order = ['Amsterdam', 'Athens', 'Barcelona', 'Berlin', 'Budapest', 'Lisbon', 'London', 'Paris', 'Rome', 'Vienna']
colors = px.colors.qualitative.Dark24[:10]
frames = []

for i, city in enumerate(cities_order):
    frame_data = df[df['city'] == city]
    Q1 = frame_data['realSum'].quantile(0.25)
    Q3 = frame_data['realSum'].quantile(0.75)
    IQR = Q3 - Q1
    upper_fence = Q3 + 1.5 * IQR
    max_y = upper_fence + 100
    frame = go.Frame(
        data=[go.Box(
            x=[city] * len(frame_data),
            y=frame_data['realSum'],
            name=city,
            marker_color=colors[i],
            boxpoints='outliers'
        )],
        layout=dict(yaxis_range=[0, 1300]),
        name=str(i+1)
    )
    frames.append(frame)

steps = []
for i, frame in enumerate(frames):
    step = dict(
        method='animate',
        args=[[frame.name], dict(mode='immediate', frame=dict(duration=1000, redraw=True), transition=dict(duration=0))],
        label=str(i+1)
    )
    steps.append(step)

fig = go.Figure(data=frames[0].data, frames=frames)

fig.update_layout(
    title='Airbnb Price Distribution Across European Cities 📊',
    xaxis_title="City",
    yaxis_title="Price (USD)",
    yaxis_range=[0, 1300],
    template='plotly_white',
    updatemenus=[{
        'type': 'buttons',
        'buttons': [{
            'label': 'Play',
            'method': 'animate',
            'args': [None, {
                'frame': {'duration': 1000, 'redraw': True},
                'mode': 'immediate'
            }]
        }, {
            'label': 'Pause',
            'method': 'animate',
            'args': [[None], {
                'frame': {'duration': 0, 'redraw': True},
                'mode': 'immediate'
            }]
        }]
    }],
    sliders=[dict(
        active=0,
        yanchor='top',
        xanchor='left',
        currentvalue=dict(
            font=dict(size=20),
            prefix='Frame:',
            visible=True,
            xanchor='right'
        ),
        transition=dict(duration=0, easing='cubic-in-out'),
        pad=dict(b=10, t=50),
        len=0.9,
        x=0.1,
        y=0,
        steps=steps
    )]
)

fig.show(config={'responsive': True})