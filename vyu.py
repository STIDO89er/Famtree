import json
import plotly.express as px
from collections import defaultdict

def load_family_data(filename="family_tree.json"):
    try:
        with open(filename, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"Error: {filename} not found.")
        return None

def visualize_family_locations():
    family_data = load_family_data()
    if not family_data:
        return
    
    # Count people by location
    location_counts = defaultdict(int)
    for person in family_data.values():
        if person['last_location']:
            location_counts[person['last_location']] += 1
    
    if not location_counts:
        print("No location data available in the family tree.")
        return
    
    # Prepare data for visualization
    locations = []
    counts = []
    for location, count in location_counts.items():
        locations.append(location)
        counts.append(count)
    
    # Create the map
    fig = px.choropleth(
        locations=locations,
        locationmode="country names",
        color=counts,
        hover_name=locations,
        title="Family Members by Location",
        color_continuous_scale=px.colors.sequential.Plasma
    )
    
    fig.update_layout(
        geo=dict(
            showframe=False,
            showcoastlines=True,
            projection_type='equirectangular'
        )
    )
    
    fig.show()

if __name__ == "__main__":
    visualize_family_locations()