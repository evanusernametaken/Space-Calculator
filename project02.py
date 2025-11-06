import math

# --- Conversion helpers (same as before) ---
def convert_years_to_seconds(years):
    days_per_year = 365.25
    hours_per_day = 24
    minutes_per_hour = 60
    seconds_per_minute = 60
    return years * days_per_year * hours_per_day * minutes_per_hour * seconds_per_minute

def convert_seconds_to_years(seconds):
    days_per_year = 365.25
    hours_per_day = 24
    minutes_per_hour = 60
    seconds_per_minute = 60
    return seconds / (days_per_year * hours_per_day * minutes_per_hour * seconds_per_minute)

def convert_distance_to_meters(distance_in_light_years):
    speed_of_light_mps = 3.0e8
    seconds_per_year = convert_years_to_seconds(1)
    return distance_in_light_years * speed_of_light_mps * seconds_per_year

def convert_acceleration(acceleration_gforce):
    g = 9.8
    return acceleration_gforce * g

# --- Relativistic travel time functions ---
def calculate_relativistic_time_flyby(acceleration, distance):
    c = 3.0e8
    # Proper time (ship)
    proper_time = (c / acceleration) * math.acosh((acceleration * distance) / (c**2) + 1)
    # Coordinate time (Earth frame)
    coordinate_time = (c / acceleration) * math.sinh(acceleration * proper_time / c)
    return proper_time, coordinate_time

def calculate_relativistic_time_visit(acceleration, distance):
    c = 3.0e8
    # Compute for half distance, then double
    half_distance = distance / 2
    proper_half, coord_half = calculate_relativistic_time_flyby(acceleration, half_distance)
    return 2 * proper_half, 2 * coord_half

# --- Main setup ---
distance_to_travel_ly = 4.37
distance_to_travel_meters = convert_distance_to_meters(distance_to_travel_ly)

acceleration_gforce = 1
acceleration_mpss = convert_acceleration(acceleration_gforce)

traveler_travel_time_seconds_flyby, observer_travel_time_seconds_flyby = calculate_relativistic_time_flyby(
    acceleration_mpss, distance_to_travel_meters
)

traveler_travel_time_years_flyby = convert_seconds_to_years(traveler_travel_time_seconds_flyby)
observer_travel_time_years_flyby = convert_seconds_to_years(observer_travel_time_seconds_flyby)

# --- Visit case ---
traveler_travel_time_seconds_visit, observer_travel_time_seconds_visit = calculate_relativistic_time_visit(
    acceleration_mpss, distance_to_travel_meters
)

traveler_travel_time_years_visit = convert_seconds_to_years(traveler_travel_time_seconds_visit)
observer_travel_time_years_visit = convert_seconds_to_years(observer_travel_time_seconds_visit)