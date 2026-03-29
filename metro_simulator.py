# Delhi Metro Route Finding Application
# Author: Rishi
# Purpose: Find best route between any two metro stations

import os
from metro_web_map import open_metro_map_in_browser

# Store metro network data
metro_data = None


def initialize_metro_network():
    """
    Loads the metro network from data file.
    Data format: LineID | StationName | CumulativeDistance
    """
    network = {}
    script_location = os.path.dirname(os.path.abspath(__file__))
    data_file_path = os.path.join(script_location, "metro_data.txt")
    
    try:
        with open(data_file_path, "r") as f:
            for metro_line in f:
                parts = [x.strip() for x in metro_line.split('|')]
                line_id, station_name, distance_value = parts
                
                if line_id not in network:
                    network[line_id] = []
                
                network[line_id].append((station_name, int(distance_value)))
    except FileNotFoundError:
        print(f"Error: Could not find metro data file at {data_file_path}")
        exit(1)
    
    return network


def parse_time_input(time_str):
    """Convert time string in HH:MM format to total minutes since midnight"""
    h, m = map(int, time_str.split(':'))
    return h * 60 + m


def format_time_output(minutes):
    """Convert minutes value back to HH:MM format"""
    hour = minutes // 60
    minute = minutes % 60
    return f"{hour:02d}:{minute:02d}"


def get_next_train_timing(current_mins):
    """
    Calculates next available train departure time.
    
    Schedule Info:
    - Service: 6:00 AM to 11:00 PM
    - Peak hours (8-10 AM & 5-7 PM): Trains every 4 minutes
    - Off-peak: Trains every 8 minutes
    """
    metro_open = 6 * 60      # 06:00
    metro_close = 23 * 60    # 23:00
    
    if current_mins < metro_open:
        print(f"Metro service starts at {format_time_output(metro_open)}")
        return metro_open
    
    if current_mins >= metro_close:
        print("Metro service has ended for the day")
        return None

    current = metro_open
    while current <= metro_close:
        # Determine if we're in peak/off-peak
        peak_1 = (8 * 60 <= current < 10 * 60)  # 08:00-10:00
        peak_2 = (17 * 60 <= current < 19 * 60)  # 17:00-19:00
        is_peak_time = peak_1 or peak_2
        
        frequency = 4 if is_peak_time else 8
        
        if current >= current_mins:
            return current
        current += frequency
    
    return None


def search_station(station_query):
    """
    Search for a station and return all lines it exists on.
    Returns list of tuples: (line_name, cumulative_distance)
    """
    found = []
    for line_name, stations_list in metro_data.items():
        for stn_name, cumulative_dist in stations_list:
            if stn_name.lower() == station_query.lower():
                found.append((line_name, cumulative_dist))
    return found


def try_direct_route(source, destination, current_time_mins):
    """
    Try to find a direct route on the same line.
    Returns True and displays info if found, False otherwise.
    """
    source_info = search_station(source)
    destination_info = search_station(destination)
    
    if not source_info:
        return False
    
    source_lines = dict(source_info)
    destination_lines = dict(destination_info)
    
    # Look for common line
    for line_on_dest, dist_to_dest in destination_info:
        if line_on_dest in source_lines:
            dist_from_source = source_lines[line_on_dest]
            travel_distance = abs(dist_to_dest - dist_from_source)
            departure_time = get_next_train_timing(current_time_mins)
            
            if departure_time is None:
                return False
            
            arrival_time = departure_time + travel_distance
            
            print(f"Direct Route Available ({line_on_dest} Line)")
            print()
            print(f"  Departing: {format_time_output(departure_time)}")
            print(f"  Arriving:  {format_time_output(arrival_time)}")
            print(f"  Duration:  {travel_distance} minutes")
            print()
            
            # Show the map
            route_details = [line_on_dest, format_time_output(departure_time), destination, 
                           format_time_output(arrival_time), travel_distance]
            open_metro_map_in_browser(metro_data, source, destination, route_details)
            return True
    
    return False


def try_single_interchange_route(source, destination, current_time_mins):
    """
    Try to find a route with one interchange station.
    Popular interchange points: Janakpuri West, Botanical Garden, Yamuna Bank
    """
    interchange_candidates = ["Janakpuri West", "Botanical Garden", "Yamuna Bank"]
    
    source_info = search_station(source)
    destination_info = search_station(destination)
    
    if not source_info or not destination_info:
        return False, None
    
    source_lines = dict(source_info)
    dest_lines = dict(destination_info)
    
    best_arrival = float('inf')
    best_route = None
    
    for interchange_point in interchange_candidates:
        interchange_info = search_station(interchange_point)
        if not interchange_info:
            continue
        
        interchange_lines = dict(interchange_info)
        
        # Find first line connecting source to interchange
        first_line = None
        for line in interchange_lines:
            if line in source_lines:
                first_line = line
                break
        
        # Find second line connecting interchange to destination
        second_line = None
        for line in interchange_lines:
            if line in dest_lines:
                second_line = line
                break
        
        if first_line and second_line and first_line != second_line:
            dist_1 = abs(interchange_lines[first_line] - source_lines[first_line])
            dist_2 = abs(dest_lines[second_line] - interchange_lines[second_line])
            
            depart_1 = get_next_train_timing(current_time_mins)
            if depart_1 is None:
                continue
            
            arrive_interchange = depart_1 + dist_1
            depart_2 = get_next_train_timing(arrive_interchange + 5)  # 5 min walk time
            if depart_2 is None:
                continue
            
            final_arrival = depart_2 + dist_2
            total_duration = final_arrival - depart_1
            
            if final_arrival < best_arrival:
                best_arrival = final_arrival
                best_route = {
                    'line1': first_line,
                    'depart1': depart_1,
                    'interchange': interchange_point,
                    'arrive_interchange': arrive_interchange,
                    'line2': second_line,
                    'depart2': depart_2,
                    'final_arrival': final_arrival,
                    'total_time': total_duration,
                    'plan': [first_line, format_time_output(depart_1), interchange_point, 
                            format_time_output(arrive_interchange), second_line, 
                            format_time_output(depart_2), format_time_output(final_arrival)]
                }
    
    if best_route:
        print(f"[+] Single Interchange Route Found")
        print()
        print(f"  1. Board {best_route['line1']} at {best_route['plan'][1]}")
        print(f"  2. Arrive at {best_route['interchange']} at {best_route['plan'][3]}")
        print(f"  3. Transfer to {best_route['line2']} (departs {best_route['plan'][5]})")
        print(f"  4. Reach destination at {best_route['plan'][6]}")
        print(f"  5. Total time: {best_route['total_time']} minutes")
        print()
        
        open_metro_map_in_browser(metro_data, source, destination, best_route['plan'])
        return True, best_route
    
    return False, None


def try_double_interchange_route(source, destination, current_time_mins):
    """
    Try to find a route with two interchange points.
    Mainly for difficult routes between Magenta and Blue-Branch lines.
    """
    source_info = search_station(source)
    destination_info = search_station(destination)
    
    if not source_info or not destination_info:
        return False
    
    source_lines = dict(source_info)
    dest_lines = dict(destination_info)
    
    source_line = list(source_lines.keys())[0]
    dest_line = list(dest_lines.keys())[0]
    
    # Only viable for certain line combinations
    special_cases = [
        ("Magenta", "Blue-Branch"),
        ("Blue-Branch", "Magenta")
    ]
    
    if (source_line, dest_line) not in special_cases:
        return False
    
    first_interchange_options = ["Janakpuri West", "Botanical Garden"]
    
    best_arrival = float('inf')
    best_route = None
    
    for first_interchange in first_interchange_options:
        first_int_info = search_station(first_interchange)
        yamuna_info = search_station("Yamuna Bank")
        
        if not first_int_info or not yamuna_info:
            continue
        
        first_int_lines = dict(first_int_info)
        yamuna_lines = dict(yamuna_info)
        
        if source_line not in first_int_lines or "Blue" not in first_int_lines:
            continue
        if "Blue" not in yamuna_lines or dest_line not in yamuna_lines:
            continue
        
        try:
            d1 = abs(first_int_lines[source_line] - source_lines[source_line])
            d2 = abs(yamuna_lines["Blue"] - first_int_lines["Blue"])
            d3 = abs(dest_lines[dest_line] - yamuna_lines[dest_line])
            
            dep1 = get_next_train_timing(current_time_mins)
            if dep1 is None:
                continue
            
            arr_int1 = dep1 + d1
            dep2 = get_next_train_timing(arr_int1 + 5)
            if dep2 is None:
                continue
            
            arr_yamuna = dep2 + d2
            dep3 = get_next_train_timing(arr_yamuna + 5)
            if dep3 is None:
                continue
            
            arr_final = dep3 + d3
            total_time = arr_final - dep1
            
            if arr_final < best_arrival:
                best_arrival = arr_final
                best_route = {
                    'line1': source_line,
                    'depart1': dep1,
                    'int1': first_interchange,
                    'arr_int1': arr_int1,
                    'line2': 'Blue',
                    'depart2': dep2,
                    'yamuna': 'Yamuna Bank',
                    'arr_yamuna': arr_yamuna,
                    'line3': dest_line,
                    'depart3': dep3,
                    'final': arr_final,
                    'total': total_time,
                    'plan': [source_line, format_time_output(dep1), first_interchange, 
                            format_time_output(arr_int1), 'Blue', format_time_output(dep2),
                            'Yamuna Bank', format_time_output(arr_yamuna), dest_line,
                            format_time_output(dep3), format_time_output(arr_final)]
                }
        except:
            continue
    
    if best_route:
        print(f"[Complex] Route with 2 Interchanges")
        print()
        print(f"  1. Take {best_route['line1']} at {best_route['plan'][1]}")
        print(f"  2. Change at {best_route['int1']} ({best_route['plan'][3]})")
        print(f"  3. Board {best_route['line2']} at {best_route['plan'][5]}")
        print(f"  4. Transfer at {best_route['yamuna']} ({best_route['plan'][7]})")
        print(f"  5. Take {best_route['line3']} at {best_route['plan'][9]}")
        print(f"  6. Arrive at {best_route['final']}")
        print(f"  Total: {best_route['total']} minutes")
        print()
        
        open_metro_map_in_browser(metro_data, source, destination, best_route['plan'])
        return True
    
    return False


# ============ APPLICATION START ============

print("=" * 50)
print("    DELHI METRO ROUTE FINDER")
print("=" * 50)
print()

metro_data = initialize_metro_network()

source_station = input("Enter source station: ").strip()
destination_station = input("Enter destination station: ").strip()
user_time = input("Enter current time (HH:MM): ").strip()
print()

# Validate input
try:
    current_mins = parse_time_input(user_time)
except ValueError:
    print("Invalid time format. Please use HH:MM format.")
    exit(1)

# Check if stations exist
source_check = search_station(source_station)
if not source_check:
    print(f"[Error] Station '{source_station}' not found in metro network.")
    exit(1)

destination_check = search_station(destination_station)
if not destination_check:
    print(f"[Error] Station '{destination_station}' not found in metro network.")
    exit(1)

print("-" * 50)
print()

# Try routes in order of preference
if try_direct_route(source_station, destination_station, current_mins):
    exit(0)

success, _ = try_single_interchange_route(source_station, destination_station, current_mins)
if success:
    exit(0)

if try_double_interchange_route(source_station, destination_station, current_mins):
    exit(0)

# No route found
print("[Alert] No viable route found between these stations.")
print("   Try checking station names for spelling.")
