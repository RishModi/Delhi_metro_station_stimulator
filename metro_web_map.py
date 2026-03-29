import json
import os
import webbrowser

# Coordinates for rendering stations on the map interface
# These are pixel positions for the HTML canvas drawing
station_coordinates = {
    # Blue Line
    "Dwarka Sector 21": (100, 150),
    "Dwarka Sector 8": (120, 170),
    "Dwarka Sector 9": (140, 190),
    "Dwarka Sector 10": (160, 210),
    "Dwarka Sector 11": (180, 230),
    "Dwarka Sector 12": (200, 250),
    "Dwarka Sector 13": (220, 270),
    "Dwarka Sector 14": (240, 290),
    "Dwarka": (260, 310),
    "Dwarka Mor": (280, 330),
    "Nawada": (300, 350),
    "Uttam Nagar West": (320, 370),
    "Uttam Nagar East": (340, 390),
    "Janakpuri West": (360, 410),
    "Janakpuri East": (380, 430),
    "Tilak Nagar": (400, 450),
    "Subhash Nagar": (420, 470),
    "Tagore Garden": (440, 490),
    "Rajouri Garden": (460, 510),
    "Ramesh Nagar": (480, 530),
    "Moti Nagar": (500, 550),
    "Kirti Nagar": (520, 570),
    "Shadipur": (540, 590),
    "Patel Nagar": (560, 610),
    "Rajendra Place": (580, 630),
    "Karol Bagh": (600, 650),
    "Jhandewalan": (620, 670),
    "RK Ashram Marg": (640, 690),
    "Rajiv Chowk": (660, 710),
    "Barakhamba Road": (680, 730),
    "Mandi House": (700, 750),
    "Supreme Court": (720, 770),
    "Indraprastha": (740, 790),
    "Yamuna Bank": (750, 800),
    "Akshardham": (770, 820),
    "Mayur Vihar-I": (790, 840),
    "Mayur Vihar Ext": (810, 860),
    "New Ashok Nagar": (830, 880),
    "Noida Sector 15": (850, 900),
    "Noida Sector 16": (870, 920),
    "Noida Sector 18": (890, 940),
    "Botanical Garden": (900, 950),
    "Noida Golf Course": (920, 970),
    "Noida City Centre": (940, 990),
    "Noida Sector 34": (960, 1010),
    "Noida Sector 52": (980, 1030),
    "Noida Sector 61": (1000, 1050),
    "Noida Sector 59": (1020, 1070),
    "Noida Sector 62": (1040, 1090),
    "Noida Electronic City": (1060, 1110),
    
    # Blue-Branch
    "Laxmi Nagar": (770, 650),
    "Nirman Vihar": (790, 630),
    "Preet Vihar": (810, 610),
    "Karkar Duma": (830, 590),
    "Anand Vihar ISBT": (850, 570),
    "Kaushambi": (870, 550),
    "Vaishali": (890, 530),
    
    # Magenta Line
    "Dabri Mor": (340, 430),
    "Dashrath Puri": (360, 410),
    "Palam": (380, 390),
    "Sadar Bazaar Cantonment": (360, 370),
    "Terminal 1 IGI": (340, 350),
    "Shankar Vihar": (360, 330),
    "Vasant Vihar": (380, 310),
    "Munirka": (400, 290),
    "RK Puram": (420, 270),
    "IIT Delhi": (440, 250),
    "Hauz Khas": (460, 230),
    "Panchsheel Park": (480, 210),
    "Chirag Delhi": (500, 190),
    "Greater Kailash": (520, 170),
    "Nehru Enclave": (540, 150),
    "Kalkaji Mandir": (560, 130),
    "Okhla NSIC": (580, 110),
    "Sukhdev Vihar": (600, 100),
    "Jamia Millia Islamia": (620, 90),
    "Okhla Vihar": (640, 80),
    "Jasola Vihar Shaheen Bagh": (660, 70),
    "Kalindi Kunj": (680, 60),
    "Okhla Bird Sanctuary": (700, 50),
}

# Color scheme for each metro line on the map
line_color_scheme = {
    "Blue": "#0066CC",
    "Blue-Branch": "#0066CC",
    "Magenta": "#A00099",
}

def extract_stations_by_line(network_data):
    """Extract list of stations for each metro line"""
    lines = {}
    for line_name, stations in network_data.items():
        lines[line_name] = [stn for stn, _ in stations]
    return lines

def generate_interactive_html_map(network_data, source, destination, route_info):
    """Generate HTML/Canvas based interactive metro map"""
    lines = extract_stations_by_line(network_data)
    
    # Create HTML content
    html_content = """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Delhi Metro Route Map</title>
        <style>
            * { margin: 0; padding: 0; box-sizing: border-box; }
            body {
                font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                display: flex;
                justify-content: center;
                align-items: center;
                min-height: 100vh;
                padding: 20px;
            }
            .container {
                background: white;
                border-radius: 15px;
                box-shadow: 0 20px 60px rgba(0,0,0,0.3);
                padding: 30px;
                max-width: 1200px;
                width: 100%;
            }
            h1 {
                text-align: center;
                color: #333;
                margin-bottom: 10px;
                font-size: 28px;
            }
            .route-info {
                text-align: center;
                color: #666;
                margin-bottom: 20px;
                font-size: 16px;
            }
            canvas {
                display: block;
                margin: 20px auto;
                border: 2px solid #ddd;
                border-radius: 8px;
                background: #f9f9f9;
            }
            .legend {
                display: flex;
                justify-content: center;
                gap: 30px;
                margin-top: 20px;
                flex-wrap: wrap;
            }
            .legend-item {
                display: flex;
                align-items: center;
                gap: 8px;
            }
            .legend-color {
                width: 30px;
                height: 3px;
                border-radius: 2px;
            }
            .source-marker {
                width: 20px;
                height: 20px;
                background: #00CC00;
                border-radius: 50%;
                border: 2px solid #333;
            }
            .dest-marker {
                width: 20px;
                height: 20px;
                background: #FF0000;
                border-radius: 50%;
                border: 2px solid #333;
            }
            .route-marker {
                width: 20px;
                height: 20px;
                background: #FFD700;
                clip-path: polygon(50% 0%, 100% 35%, 82% 100%, 18% 100%, 0% 35%);
            }
            .info-box {
                background: #f0f0f0;
                padding: 20px;
                border-radius: 8px;
                margin-top: 20px;
                text-align: center;
                color: #333;
            }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>Delhi Metro Route Map</h1>
            <div class="route-info">
                <strong>From:</strong> <span style="color: #00CC00;">""" + source + """</span> 
                <strong style="margin: 0 10px;">→</strong>
                <strong>To:</strong> <span style="color: #FF0000;">""" + destination + """</span>
            </div>
            
            <canvas id="metroMap" width="1100" height="1200"></canvas>
            
            <div class="legend">
                <div class="legend-item">
                    <div class="legend-color" style="background: #0066CC; width: 50px;"></div>
                    <span>Blue Line</span>
                </div>
                <div class="legend-item">
                    <div class="legend-color" style="background: #A00099; width: 50px;"></div>
                    <span>Magenta Line</span>
                </div>
                <div class="legend-item">
                    <div class="source-marker"></div>
                    <span>Source Station</span>
                </div>
                <div class="legend-item">
                    <div class="dest-marker"></div>
                    <span>Destination</span>
                </div>
                <div class="legend-item">
                    <div class="route-marker"></div>
                    <span>Route Path</span>
                </div>
            </div>
            
            <div class="info-box">
                Interactive Metro Map - Showing your selected route
            </div>
        </div>

        <script>
            const canvas = document.getElementById('metroMap');
            const ctx = canvas.getContext('2d');
            
            const stationCoords = """ + json.dumps(station_coordinates) + """;
            const lineColors = """ + json.dumps(line_color_scheme) + """;
            const lines = """ + json.dumps(lines) + """;
            const source = '""" + source + """';
            const destination = '""" + destination + """';
            const routeStations = """ + json.dumps(parse_route_stations(source, destination, route_info)) + """;
            
            // Draw metro lines
            Object.entries(lines).forEach(([lineName, stations]) => {
                ctx.strokeStyle = lineColors[lineName] || '#000';
                ctx.lineWidth = 4;
                ctx.lineCap = 'round';
                ctx.lineJoin = 'round';
                
                for (let i = 0; i < stations.length - 1; i++) {
                    const stn1 = stations[i];
                    const stn2 = stations[i + 1];
                    
                    if (stationCoords[stn1] && stationCoords[stn2]) {
                        const [x1, y1] = stationCoords[stn1];
                        const [x2, y2] = stationCoords[stn2];
                        ctx.beginPath();
                        ctx.moveTo(x1, y1);
                        ctx.lineTo(x2, y2);
                        ctx.stroke();
                    }
                }
            });
            
            // Draw all stations
            Object.entries(stationCoords).forEach(([station, [x, y]]) => {
                ctx.fillStyle = '#FFFFFF';
                ctx.strokeStyle = '#000';
                ctx.lineWidth = 2;
                ctx.beginPath();
                ctx.arc(x, y, 6, 0, Math.PI * 2);
                ctx.fill();
                ctx.stroke();
            });
            
            // Highlight route stations
            routeStations.forEach(station => {
                if (stationCoords[station]) {
                    const [x, y] = stationCoords[station];
                    ctx.fillStyle = '#FFD700';
                    ctx.beginPath();
                    ctx.moveTo(x, y - 8);
                    ctx.lineTo(x + 8, y + 8);
                    ctx.lineTo(x - 8, y + 8);
                    ctx.closePath();
                    ctx.fill();
                    ctx.strokeStyle = '#FF8C00';
                    ctx.lineWidth = 2;
                    ctx.stroke();
                }
            });
            
            // Highlight source
            if (stationCoords[source]) {
                const [x, y] = stationCoords[source];
                ctx.fillStyle = '#00CC00';
                ctx.beginPath();
                ctx.arc(x, y, 10, 0, Math.PI * 2);
                ctx.fill();
                ctx.strokeStyle = '#333';
                ctx.lineWidth = 2;
                ctx.stroke();
            }
            
            // Highlight destination
            if (stationCoords[destination]) {
                const [x, y] = stationCoords[destination];
                ctx.fillStyle = '#FF0000';
                ctx.beginPath();
                ctx.arc(x, y, 10, 0, Math.PI * 2);
                ctx.fill();
                ctx.strokeStyle = '#333';
                ctx.lineWidth = 2;
                ctx.stroke();
            }
        </script>
    </body>
    </html>
    """
    
    return html_content

def parse_route_stations(source, destination, route_info):
    """Parse route information to extract intermediate stations"""
    if not route_info:
        return [source, destination]
    
    route_stations = [source]
    
    # Extract intermediate stations based on route_info length
    if len(route_info) >= 7:
        if len(route_info) == 7:  # Direct route
            pass
        elif len(route_info) >= 11:  # Has interchange
            if route_info[2]:
                route_stations.append(route_info[2])
            if len(route_info) > 11 and route_info[6]:
                route_stations.append(route_info[6])
    
    route_stations.append(destination)
    return route_stations

def open_metro_map_in_browser(network_data, source, destination, route_info):
    """Generate and display interactive metro map in web browser"""
    html_content = generate_interactive_html_map(network_data, source, destination, route_info)
    
    # Save HTML file
    script_dir = os.path.dirname(os.path.abspath(__file__))
    html_file = os.path.join(script_dir, 'metro_route_map.html')
    
    with open(html_file, 'w', encoding='utf-8') as f:
        f.write(html_content)
    
    print("\n[Map] Interactive route map created: metro_route_map.html")
    
    # Open in browser
    try:
        webbrowser.open('file://' + os.path.abspath(html_file))
        print("[Browser] Map opening in your default browser...")
    except Exception as e:
        print(f"Note: Please open metro_route_map.html to view the map")
    
    return html_file
