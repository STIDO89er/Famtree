# import json
# import plotly.express as px
# import plotly.graph_objects as go
# from collections import defaultdict
# import dash
# from dash import dcc, html, Input, Output, State

# def load_family_data(filename="family_tree.json"):
#     try:
#         with open(filename, 'r') as f:
#             return json.load(f)
#     except FileNotFoundError:
#         print(f"Error: {filename} not found.")
#         return None

# def get_family_branch(family_data, root_name, relationship_types=['spouse', 'child']):
#     """Get all people connected to root_name through specified relationships"""
#     branch = set()
#     to_process = [root_name]
    
#     while to_process:
#         current = to_process.pop()
#         if current in branch:
#             continue
#         branch.add(current)
        
#         # Add all relationships
#         for rel in relationship_types:
#             if rel in family_data.get(current, {}):
#                 if isinstance(family_data[current][rel], list):
#                     to_process.extend(family_data[current][rel])
#                 else:
#                     to_process.append(family_data[current][rel])
    
#     return branch

# def prepare_visualization_data(family_data):
#     if not family_data:
#         return None
    
#     # Identify family branches
#     hamada_branch = set()
#     almalazi_branch = set()
    
#     for name in family_data:
#         if 'Hamada' in name:
#             hamada_branch.update(get_family_branch(family_data, name))
#         if 'Almalazi' in name:
#             almalazi_branch.update(get_family_branch(family_data, name))
    
#     # Organize data by location
#     location_data = defaultdict(lambda: {
#         'names': [],
#         'hamada_count': 0,
#         'almalazi_count': 0,
#         'other_count': 0,
#         'total': 0
#     })
    
#     for person_name, person_data in family_data.items():
#         if not person_data.get('last_location'):
#             continue
        
#         loc = person_data['last_location']
#         location_data[loc]['names'].append(person_name)
#         location_data[loc]['total'] += 1
        
#         if person_name in hamada_branch:
#             location_data[loc]['hamada_count'] += 1
#         elif person_name in almalazi_branch:
#             location_data[loc]['almalazi_count'] += 1
#         else:
#             location_data[loc]['other_count'] += 1
    
#     # Convert to lists for plotting
#     locations = []
#     hamada_counts = []
#     almalazi_counts = []
#     other_counts = []
#     totals = []
#     name_lists = []
    
#     for loc, data in location_data.items():
#         locations.append(loc)
#         hamada_counts.append(data['hamada_count'])
#         almalazi_counts.append(data['almalazi_count'])
#         other_counts.append(data['other_count'])
#         totals.append(data['total'])
#         name_lists.append("<br>".join(data['names']))
    
#     return {
#         'locations': locations,
#         'hamada_counts': hamada_counts,
#         'almalazi_counts': almalazi_counts,
#         'other_counts': other_counts,
#         'totals': totals,
#         'name_lists': name_lists,
#         'hamada_branch': hamada_branch,
#         'almalazi_branch': almalazi_branch
#     }

# def create_family_map(visualization_data):
#     if not visualization_data:
#         return go.Figure()
    
#     # Create base figure with country borders
#     fig = go.Figure(go.Choropleth(
#         locations=visualization_data['locations'],
#         locationmode="country names",
#         z=visualization_data['totals'],
#         colorscale=[[0, 'rgba(200,200,200,0.1)'], [1, 'rgba(100,100,100,0.3)']],
#         showscale=False,
#         hoverinfo='none',
#         marker_line_color='rgba(0,0,0,0.5)',
#         marker_line_width=1,
#         name="Country Borders"
#     ))
    
#     # Add Hamada family (soft green)
#     fig.add_trace(go.Choropleth(
#         locations=visualization_data['locations'],
#         locationmode="country names",
#         z=visualization_data['hamada_counts'],
#         colorscale=[[0, 'rgba(0,0,0,0)'], [1, 'rgba(180,230,180,0.7)']],
#         showscale=False,
#         hoverinfo='text',
#         text=visualization_data['name_lists'],
#         hoverlabel=dict(bgcolor="rgba(255,255,255,0.8)", font=dict(color="black")),
#         name="Hamada Family",
#         customdata=visualization_data['locations']
#     ))
    
#     # Add Almalazi family (soft red)
#     fig.add_trace(go.Choropleth(
#         locations=visualization_data['locations'],
#         locationmode="country names",
#         z=visualization_data['almalazi_counts'],
#         colorscale=[[0, 'rgba(0,0,0,0)'], [1, 'rgba(230,180,180,0.7)']],
#         showscale=False,
#         hoverinfo='text',
#         text=visualization_data['name_lists'],
#         hoverlabel=dict(bgcolor="rgba(255,255,255,0.8)", font=dict(color="black")),
#         name="Almalazi Family",
#         customdata=visualization_data['locations']
#     ))
    
#     # Update layout
#     fig.update_layout(
#         title="Family Members by Location (Hamada=Green, Almalazi=Red)",
#         geo=dict(
#             showframe=False,
#             showcoastlines=True,
#             projection_type='natural earth',
#             bgcolor='rgba(240,240,240,1)',
#             landcolor='rgba(220,220,220,1)'
#         ),
#         paper_bgcolor='rgba(240,240,240,1)',
#         height=800,
#         margin=dict(l=20, r=20, t=60, b=20)
#     )
    
#     return fig

# # Create Dash app for search functionality
# app = dash.Dash(__name__)

# app.layout = html.Div([
#     html.Div([
#         html.H1("Family Location Visualization"),
#         html.Div([
#             dcc.Input(id='search-input', type='text', placeholder='Search by country or name...'),
#             html.Button('Search', id='search-button'),
#         ], style={'margin': '20px'}),
#         html.Div(id='search-results', style={'margin': '20px'}),
#     ], style={'width': '25%', 'float': 'left', 'padding': '20px'}),
    
#     html.Div([
#         dcc.Graph(id='family-map', style={'height': '90vh'})
#     ], style={'width': '70%', 'float': 'right', 'padding': '20px'})
# ])

# @app.callback(
#     Output('family-map', 'figure'),
#     Input('search-button', 'n_clicks'),
#     State('search-input', 'value')
# )
# def update_map(n_clicks, search_term):
#     family_data = load_family_data()
#     if not family_data:
#         return go.Figure()
    
#     vis_data = prepare_visualization_data(family_data)
#     fig = create_family_map(vis_data)
    
#     # Highlight searched country if search term matches a country
#     if search_term and vis_data:
#         search_term = search_term.strip().lower()
#         matched_countries = [i for i, loc in enumerate(vis_data['locations']) 
#                            if loc.lower().startswith(search_term)]
        
#         if matched_countries:
#             # Highlight the first matched country
#             idx = matched_countries[0]
#             fig.add_trace(go.Choropleth(
#                 locations=[vis_data['locations'][idx]],
#                 locationmode="country names",
#                 z=[1],
#                 colorscale=[[0, 'rgba(0,0,0,0)'], [1, 'rgba(100,100,255,0.5)']],
#                 showscale=False,
#                 hoverinfo='none',
#                 name="Search Result"
#             ))
    
#     return fig

# @app.callback(
#     Output('search-results', 'children'),
#     Input('search-button', 'n_clicks'),
#     State('search-input', 'value')
# )
# def update_search_results(n_clicks, search_term):
#     if not search_term:
#         return "Enter a country name or family member name to search"
    
#     family_data = load_family_data()
#     if not family_data:
#         return "No family data loaded"
    
#     search_term = search_term.strip().lower()
#     results = []
    
#     # Search by country
#     matched_countries = set()
#     for person, data in family_data.items():
#         if data.get('last_location', '').lower().startswith(search_term):
#             matched_countries.add(data['last_location'])
    
#     # Search by name
#     matched_names = [name for name in family_data if search_term in name.lower()]
    
#     # Prepare results display
#     result_elements = []
    
#     if matched_countries:
#         result_elements.append(html.H3(f"Matching Countries: {len(matched_countries)}"))
#         result_elements.append(html.Ul([html.Li(country) for country in sorted(matched_countries)]))
    
#     if matched_names:
#         result_elements.append(html.H3(f"Matching Names: {len(matched_names)}"))
#         result_elements.append(html.Ul([html.Li(name) for name in sorted(matched_names)]))
    
#     if not matched_countries and not matched_names:
#         return html.Div("No matches found", style={'color': 'red'})
    
#     return html.Div(result_elements)

# # ... [keep all the previous code the same until the very end] ...

# if __name__ == '__main__':
#     # First prepare the visualization data
#     family_data = load_family_data()
#     vis_data = prepare_visualization_data(family_data)
    
#     # Run the Dash app with the updated method
#     app.run(debug=True)  # Changed from app.run_server()


import json
import random
import plotly.graph_objects as go
from collections import defaultdict

# --- Load Data ---
def load_family_data(filename="family_tree.json"):
    try:
        with open(filename, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"Error: {filename} not found.")
        return None

# --- Family Branch Detection ---
def get_family_branch(family_data, root_name):
    branch = set()
    to_process = [root_name]
    while to_process:
        current = to_process.pop()
        if current in branch:
            continue
        branch.add(current)
        for rel in ['spouse', 'child']:
            if rel in family_data.get(current, {}):
                if isinstance(family_data[current][rel], list):
                    to_process.extend(family_data[current][rel])
                else:
                    to_process.append(family_data[current][rel])
    return branch

# --- Prepare Data ---
def prepare_data(family_data):
    if not family_data:
        return None
    
    hamada_branch = set()
    almalazi_branch = set()
    for name in family_data:
        if 'Hamada' in name:
            hamada_branch.update(get_family_branch(family_data, name))
        if 'Almalazi' in name:
            almalazi_branch.update(get_family_branch(family_data, name))
    
    location_data = defaultdict(lambda: {
        'names': [], 'hamada': [], 'almalazi': [], 'others': []
    })
    
    for name, data in family_data.items():
        if not data.get('last_location'):
            continue
        loc = data['last_location']
        location_data[loc]['names'].append(name)
        if name in hamada_branch:
            location_data[loc]['hamada'].append(name)
        elif name in almalazi_branch:
            location_data[loc]['almalazi'].append(name)
        else:
            location_data[loc]['others'].append(name)
    
    return location_data

# --- Generate Clouds ---
def generate_clouds():
    clouds = []
    for _ in range(15):  # Number of clouds
        clouds.append({
            'lon': random.uniform(-180, 180),
            'lat': random.uniform(-60, 70),  # Avoid polar regions
            'size': random.uniform(5, 15),
            'opacity': random.uniform(0.3, 0.7)
        })
    return clouds

# --- Create Map ---
def create_map(location_data):
    fig = go.Figure()
    
    # Base Map (Oceans & Land)
    fig.add_trace(go.Choropleth(
        locationmode="country names",
        locations=list(location_data.keys()),
        z=[1]*len(location_data),  # Dummy data
        colorscale=[[0, 'rgba(0,0,0,0)'], [1, 'rgba(0,0,0,0)']],
        showscale=False,
        hoverinfo='none',
        marker_line_color='rgba(50,50,50,0.2)',
        marker_line_width=0.5
    ))
    
    # Add Countries with Family Data
    for loc, data in location_data.items():
        total = len(data['names'])
        if not total:
            continue
        
        # Prepare hover text
        hover_text = (
            f"<b>{loc}</b><br>"
            f"Total: {total}<br><br>"
            f"<b>Hamada Family:</b><br>" + ("<br>".join(data['hamada'][:5]) + ("<br>+ " + str(len(data['hamada'])-5) + " more..." if len(data['hamada'])>5 else "")) + "<br><br>" +

            f"<b>Almalazi Family:</b><br>" + ("<br>".join(data['almalazi'][:5]) + 
            ("<br>+ " + str(len(data['almalazi'])-5) + " more..." if len(data['almalazi'])>5 else "")
        )
        )
        # Color based on dominant family
        if len(data['hamada']) > len(data['almalazi']):
            color = 'rgba(180,230,180,0.7)'  # Green for Hamada
        elif len(data['almalazi']) > len(data['hamada']):
            color = 'rgba(230,180,180,0.7)'  # Red for Almalazi
        else:
            color = 'rgba(200,200,230,0.7)'  # Blue for neutral
        
        fig.add_trace(go.Choropleth(
            locationmode="country names",
            locations=[loc],
            z=[1],
            colorscale=[[0, 'rgba(0,0,0,0)'], [1, color]],
            showscale=False,
            hoverinfo='text',
            text=hover_text,
            hoverlabel=dict(bgcolor="rgba(255,255,255,0.9)", font=dict(size=12))
        ))
    
    # Add Clouds (Animated)
    clouds = generate_clouds()
    for cloud in clouds:
        fig.add_trace(go.Scattergeo(
            lon=[cloud['lon']],
            lat=[cloud['lat']],
            mode='markers',
            marker=dict(
                size=cloud['size'],
                symbol='circle',
                opacity=cloud['opacity'],
                color='white'
            ),
            hoverinfo='none',
            name=''
        ))
    
    # Layout Enhancements
    fig.update_layout(
        title_text="🌍 Family World Map | Hamada (Green) vs Almalazi (Red)",
        geo=dict(
            showframe=False,
            showcoastlines=True,
            showocean=True,
            oceancolor='rgba(100,150,255,0.4)',
            landcolor='rgba(220,220,200,0.7)',
            lakecolor='rgba(100,150,255,0.3)',
            projection_type='natural earth',
            bgcolor='rgba(170,210,255,0.2)'
        ),
        paper_bgcolor='aliceblue',
        height=800,
        margin=dict(l=20, r=20, t=80, b=20)
    )
    
    # Animation for clouds
    frames = [go.Frame(
        data=[go.Scattergeo(
            lon=[c['lon'] + random.uniform(-5,5) for c in clouds],
            lat=[c['lat'] + random.uniform(-2,2) for c in clouds]
        )],
        name=f"frame_{i}"
    ) for i in range(5)]
    
    fig.frames = frames
    fig.update_layout(updatemenus=[{
        "buttons": [
            {
                "args": [None, {"frame": {"duration": 500, "redraw": True}, "fromcurrent": True}],
                "label": "Play Clouds Animation",
                "method": "animate"
            }
        ],
        "type": "buttons"
    }])
    
    return fig

# --- Main ---
if __name__ == "__main__":
    family_data = load_family_data()
    if not family_data:
        print("Failed to load data. Check if family_tree.json exists.")
    else:
        location_data = prepare_data(family_data)
        fig = create_map(location_data)
        fig.show()