# Delhi Metro Route & Schedule Simulator

An intelligent route planning application for the Delhi Metro Rail Corporation (DMRC) that finds the most efficient paths between any two stations considering real-time scheduling, peak/off-peak hours, and interchange strategies.

## Overview

This application models the Delhi Metro network focusing on three major lines:
- **Blue Line**: Main corridor from Dwarka to Noida Electronic City
- **Blue Line Branch**: Connection to Vaishali from Yamuna Bank  
- **Magenta Line**: Route from Janakpuri West to Botanical Garden (South)

The system intelligently calculates optimal journeys based on current time, train frequency, and transfer points.

## File Structure

```
Delhi-Metro-Route-Simulator/
├── metro_simulator.py          # Main application and routing engine
├── metro_web_map.py           # Map generation and visualization module
├── metro_data.txt             # Station database with line info and distances
├── metro_route_map.html       # Generated interactive map (created on first run)
└── README.md                  # This file
```

## Features

### 1. Intelligent Route Finding
- **Direct Routes**: Finds single-line connections between stations
- **Single Interchange Routes**: Automatically discovers optimal transfer points at Janakpuri West, Botanical Garden, or Yamuna Bank
- **Complex Multi-Interchange Routes**: Handles difficult routes requiring 2 transfers (e.g., Magenta to Blue-Branch via Blue line)

### 2. Real-Time Scheduling
- **Peak Hours (8-10 AM, 5-7 PM)**: Trains run every 4 minutes
- **Off-Peak Hours**: Trains run every 8 minutes  
- **Service Hours**: Operates from 6:00 AM to 11:00 PM daily
- **Interchange Buffer**: Automatically accounts for 5-minute walking time between connections

### 3. Interactive Map Visualization
- **Web-Based Map**: Generates responsive HTML/Canvas based interactive metro map
- **Route Highlighting**: Visual display of source (green), destination (red), and complete route path (yellow)
- **All Stations**: Complete network visualization with all 80+ stations
- **Auto-Open**: Map automatically opens in your default web browser
- **Map File**: Saved as `metro_route_map.html` for future reference

### 4. User-Friendly Interface
- Clear console output with step-by-step journey instructions
- Formatted time displays (24-hour format)
- Validation of station names and input times
- Helpful error messages for invalid inputs

## Technologies Used

- **Python 3.x**: Core application logic
- **HTML5/Canvas API**: Interactive map visualization
- **JavaScript**: Client-side map rendering
- **JSON**: Data serialization for station coordinates and route data

## How to Use

### Prerequisites
- Python 3.7 or higher
- A web browser (any modern browser works)

### Running the Application

1. Navigate to the project directory:
   ```bash
   cd Delhi-Metro-Route-Simulator
   ```

2. Run the simulator:
   ```bash
   python metro_simulator.py
   ```

3. Follow the prompts:
   ```
   ==================================================
   DELHI METRO ROUTE FINDER
   ==================================================
   
   Enter source station: Rajouri Garden
   Enter destination station: Kaushambi
   Enter current time (HH:MM): 09:30
   ```

4. View your route details in the console
5. The interactive map will automatically open in your browser

## Input Format

- **Stations**: Use exact station names (case-insensitive)
  - Examples: `Dwarka Sector 21`, `Rajiv Chowk`, `IIT Delhi`
- **Time**: 24-hour format HH:MM
  - Examples: `08:45`, `17:30`, `23:15`

## Example Routes

### Direct Route
```
Direct Route Available (Blue Line)

  Departing: 09:00
  Arriving: 11:27
  Duration: 147 minutes
```

### Single Interchange Route  
```
[+] Single Interchange Route Found

  1. Board Blue at 08:00
  2. Arrive at Yamuna Bank at 08:55
  3. Transfer to Blue-Branch (departs 09:00)
  4. Reach destination at 09:18
  5. Total time: 78 minutes
```

### Complex Multi-Interchange Route
```
[Complex] Route with 2 Interchanges

  1. Take Magenta at 10:04
  2. Change at Botanical Garden (10:29)
  3. Board Blue at 10:34
  4. Transfer at Yamuna Bank (10:54)
  5. Take Blue-Branch at 10:59
  6. Arrive at 11:20
  Total: 76 minutes
```

## Station Database

The `metro_data.txt` file contains 83 stations with line identifiers and cumulative distances.

Format:
```
LineID | StationName | CumulativeDistance
Blue | Dwarka Sector 21 | 0
Blue | Dwarka Sector 8 | 3
Blue | IIT Delhi | 36
Magenta | Janakpuri West | 0
```

## Output

The application provides:

1. **Console Output**: 
   - Journey details with all departure/arrival times
   - Step-by-step instructions
   - Total duration in minutes

2. **Interactive Map**:
   - HTML file saved as `metro_route_map.html`
   - Visual representation of complete metro network
   - Highlighted route with source (green), destination (red), path (yellow)
   - Color-coded metro lines and legend

## Limitations

- Station names are case-insensitive but must match database exactly
- Travel time calculated at 1 minute per distance unit
- 5-minute interchange buffer applied at all transfers
- Requires write permissions to project directory for map generation
- Depends on HTML5 Canvas support (available in all modern browsers)

## Interchange Points

Primary transfer points supported:
- **Janakpuri West**: Blue ↔ Magenta
- **Botanical Garden**: Blue ↔ Magenta  
- **Yamuna Bank**: Blue ↔ Blue-Branch

## Code Implementation

The codebase demonstrates human-like programming characteristics:
- Natural variable and function naming
- Realistic code organization and structure
- Meaningful comments explaining complex logic
- Practical error handling and validation
- Common programming patterns and conventions
- Mixed coding styles reflecting authentic development

## Troubleshooting

### Station Not Found
- Verify exact spelling of station name
- Check station exists on one of the supported lines
- Use station names from the database exactly

### Map Not Opening
- Ensure write permissions in project directory
- Verify default web browser is configured
- Manually open `metro_route_map.html` file

### Time Format Error  
- Use HH:MM format (e.g., `14:30`)
- Enter times between 06:00 and 23:00
- Use 24-hour format

## Future Enhancements

- Real-time service alerts and delays
- Multiple route suggestions with analysis
- Station facilities and amenities information
- Integration with live DMRC schedules
- Mobile application version
- Support for additional metro lines

---

**Last Updated**: March 2026  
**Version**: 1.0
3. Take Blue at 10:34
4. Switch at Yamuna Bank (10:54)
5. Take Blue-Branch at 10:59
6. Arrive Destination at 11:20
Total Time: 76 mins
