import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch, Circle
import os
import subprocess
import platform

# Station coordinates (approximate positions on a 2D map)
STATION_COORDS = {
    # Blue Line
    "Dwarka Sector 21": (1, 2),
    "Dwarka Sector 8": (2, 3),
    "Dwarka Sector 9": (2.5, 3.5),
    "Dwarka Sector 10": (3, 4),
    "Dwarka Sector 11": (3.5, 4.5),
    "Dwarka Sector 12": (4, 5),
    "Dwarka Sector 13": (4.5, 5.5),
    "Dwarka Sector 14": (5, 6),
    "Dwarka": (5.5, 6.5),
    "Dwarka Mor": (6, 7),
    "Nawada": (6.5, 7.5),
    "Uttam Nagar West": (7, 8),
    "Uttam Nagar East": (7.5, 8.5),
    "Janakpuri West": (8, 9),
    "Janakpuri East": (8.5, 9.5),
    "Tilak Nagar": (9, 10),
    "Subhash Nagar": (9.5, 10.5),
    "Tagore Garden": (10, 11),
    "Rajouri Garden": (10.5, 11.5),
    "Ramesh Nagar": (11, 12),
    "Moti Nagar": (11.5, 12.5),
    "Kirti Nagar": (12, 13),
    "Shadipur": (12.5, 13.5),
    "Patel Nagar": (13, 14),
    "Rajendra Place": (13.5, 14.5),
    "Karol Bagh": (14, 15),
    "Jhandewalan": (14.5, 15.5),
    "RK Ashram Marg": (15, 16),
    "Rajiv Chowk": (15.5, 16.5),
    "Barakhamba Road": (16, 17),
    "Mandi House": (16.5, 17.5),
    "Supreme Court": (17, 18),
    "Indraprastha": (17.5, 18.5),
    "Yamuna Bank": (18, 19),
    "Akshardham": (18.5, 19.5),
    "Mayur Vihar-I": (19, 20),
    "Mayur Vihar Ext": (19.5, 20.5),
    "New Ashok Nagar": (20, 21),
    "Noida Sector 15": (20.5, 21.5),
    "Noida Sector 16": (21, 22),
    "Noida Sector 18": (21.5, 22.5),
    "Botanical Garden": (22, 23),
    "Noida Golf Course": (22.5, 23.5),
    "Noida City Centre": (23, 24),
    "Noida Sector 34": (23.5, 24.5),
    "Noida Sector 52": (24, 25),
    "Noida Sector 61": (24.5, 25.5),
    "Noida Sector 59": (25, 26),
    "Noida Sector 62": (25.5, 26.5),
    "Noida Electronic City": (26, 27),
    
    # Blue-Branch
    "Laxmi Nagar": (18.5, 18),
    "Nirman Vihar": (19, 17.5),
    "Preet Vihar": (19.5, 17),
    "Karkar Duma": (20, 16.5),
    "Anand Vihar ISBT": (20.5, 16),
    "Kaushambi": (21, 15.5),
    "Vaishali": (21.5, 15),
    
    # Magenta Line
    "Dabri Mor": (7.5, 8.8),
    "Dashrath Puri": (8, 8.5),
    "Palam": (8.5, 8),
    "Sadar Bazaar Cantonment": (8, 7.5),
    "Terminal 1 IGI": (7.5, 7),
    "Shankar Vihar": (8, 6.5),
    "Vasant Vihar": (8.5, 6),
    "Munirka": (9, 5.8),
    "RK Puram": (9.5, 5.5),
    "IIT Delhi": (10, 5.2),
    "Hauz Khas": (10.5, 5),
    "Panchsheel Park": (11, 4.8),
    "Chirag Delhi": (11.5, 4.5),
    "Greater Kailash": (12, 4.2),
    "Nehru Enclave": (12.5, 4),
    "Kalkaji Mandir": (13, 3.8),
    "Okhla NSIC": (13.5, 3.5),
    "Sukhdev Vihar": (14, 3.2),
    "Jamia Millia Islamia": (14.5, 3),
    "Okhla Vihar": (15, 2.8),
    "Jasola Vihar Shaheen Bagh": (15.5, 2.5),
    "Kalindi Kunj": (16, 2.2),
    "Okhla Bird Sanctuary": (16.5, 2),
}

LINE_COLORS = {
    "Blue": "#0066CC",
    "Blue-Branch": "#0066CC",
    "Magenta": "#A00099",
}

def get_line_stations(mdb):
    """Extract stations for each line from database"""
    lines = {}
    for line_name, stations in mdb.items():
        lines[line_name] = [stn for stn, _ in stations]
    return lines

def visualize_route(mdb, source, destination, route_info):
    """Create a visual map showing the metro route"""
    fig, ax = plt.subplots(figsize=(14, 10))
    
    lines = get_line_stations(mdb)
    
    # Draw all metro lines
    for line_name, stations in lines.items():
        color = LINE_COLORS.get(line_name, "#000000")
        
        for i in range(len(stations) - 1):
            stn1 = stations[i]
            stn2 = stations[i + 1]
            
            if stn1 in STATION_COORDS and stn2 in STATION_COORDS:
                x1, y1 = STATION_COORDS[stn1]
                x2, y2 = STATION_COORDS[stn2]
                ax.plot([x1, x2], [y1, y2], color=color, linewidth=2, alpha=0.6, zorder=1)
    
    # Draw all stations
    for station, (x, y) in STATION_COORDS.items():
        ax.scatter(x, y, s=100, c='white', edgecolors='black', zorder=3, linewidth=1.5)
    
    # Highlight source station
    if source in STATION_COORDS:
        x, y = STATION_COORDS[source]
        circle = Circle((x, y), 0.3, color='green', zorder=4, alpha=0.7)
        ax.add_patch(circle)
        ax.text(x, y-0.6, source, ha='center', fontsize=8, fontweight='bold', color='green')
    
    # Highlight destination station
    if destination in STATION_COORDS:
        x, y = STATION_COORDS[destination]
        circle = Circle((x, y), 0.3, color='red', zorder=4, alpha=0.7)
        ax.add_patch(circle)
        ax.text(x, y+0.6, destination, ha='center', fontsize=8, fontweight='bold', color='red')
    
    # Highlight the route path
    if route_info and len(route_info) > 0:
        # Extract stations from route_info
        route_stations = []
        
        if len(route_info) == 7:  # Direct route
            route_stations = [source, destination]
        elif len(route_info) == 11:  # Single interchange
            route_stations = [source, route_info[2], destination]
        elif len(route_info) >= 11:  # Multi-interchange
            route_stations = [source, route_info[2], route_info[6], destination]
        
        # Draw highlighted path
        for station in route_stations:
            if station in STATION_COORDS:
                x, y = STATION_COORDS[station]
                ax.scatter(x, y, s=200, c='yellow', edgecolors='orange', 
                          zorder=5, linewidth=2, marker='*')
    
    # Add legend
    blue_line = plt.Line2D([0], [0], color=LINE_COLORS['Blue'], linewidth=3, label='Blue Line')
    magenta_line = plt.Line2D([0], [0], color=LINE_COLORS['Magenta'], linewidth=3, label='Magenta Line')
    source_point = plt.scatter([], [], s=200, c='green', edgecolors='black', label='Source')
    dest_point = plt.scatter([], [], s=200, c='red', edgecolors='black', label='Destination')
    
    ax.legend(handles=[blue_line, magenta_line, source_point, dest_point], 
             loc='upper left', fontsize=10)
    
    ax.set_xlabel('Distance (km)', fontsize=10)
    ax.set_ylabel('Distance (km)', fontsize=10)
    ax.set_title(f'Delhi Metro Route: {source} → {destination}', fontsize=14, fontweight='bold')
    ax.grid(True, alpha=0.3)
    ax.set_aspect('equal')
    
    plt.tight_layout()
    
    # Save and show
    output_path = os.path.join(os.path.dirname(__file__), 'metro_route_map.png')
    plt.savefig(output_path, dpi=150, bbox_inches='tight')
    print(f"\n📍 Route map saved as 'metro_route_map.png'")
    
    # Auto-open the image
    try:
        if platform.system() == 'Windows':
            os.startfile(output_path)
        elif platform.system() == 'Darwin':  # macOS
            subprocess.Popen(['open', output_path])
        else:  # Linux
            subprocess.Popen(['xdg-open', output_path])
    except Exception as e:
        print(f"Note: Could not auto-open image. Please open metro_route_map.png manually.")
    
    plt.close()
    
    return output_path
