#project01.py
import math
def convert_years_to_seconds(years):
    # Convert years to seconds
    days = years * 365.25       # account for leap years
    hours = days * 24
    minutes = hours * 60
    seconds = minutes * 60
    return seconds


def convert_seconds_to_years(seconds):
    # Convert seconds to years
    return seconds / convert_years_to_seconds(1)


def convert_distance_to_meters(distance_in_light_years):
    # 1 light year ≈ 9.4607 × 10^15 meters
    meters_per_light_year = 9.4607e15
    return distance_in_light_years * meters_per_light_year


def convert_acceleration(acceleration_gforce):
    # 1 g ≈ 9.8 m/s^2
    g_to_mpss = 9.8
    return acceleration_gforce * g_to_mpss


def calculate_newtonian_time_flyby(acceleration, distance):
    # distance = 0.5 * a * t^2 → t = sqrt(2d/a)
    return math.sqrt(2 * distance / acceleration)


def calculate_newtonian_time_visit(acceleration, distance):
    # Accelerate half the distance, decelerate the other half
    # Half distance = 0.5 * a * (t_half^2)
    # t_half = sqrt(d / a)
    # Total time = 2 * t_half
    t_half = math.sqrt(distance / acceleration)
    return 2 * t_half


# --- Variables and calculations ---
distance_to_travel_ly = 4.37  # distance in light years (to Proxima Centauri)
distance_to_travel_meters = convert_distance_to_meters(distance_to_travel_ly)

acceleration_gforce = 1  # in g's
acceleration_mpss = convert_acceleration(acceleration_gforce)

# Flyby case
travel_time_seconds_flyby = calculate_newtonian_time_flyby(acceleration_mpss, distance_to_travel_meters)
travel_time_years_flyby = convert_seconds_to_years(travel_time_seconds_flyby)

# Visit case (must slow down)
travel_time_seconds_visit = calculate_newtonian_time_visit(acceleration_mpss, distance_to_travel_meters)
travel_time_years_visit = convert_seconds_to_years(travel_time_seconds_visit)

print(f"Distance to travel: {distance_to_travel_ly} light years")
print(f"Acceleration: {acceleration_gforce} g's ({acceleration_mpss:.2f} m/s²)")
print(f"Flyby travel time: {travel_time_years_flyby:.2f} years")
print(f"Visit travel time: {travel_time_years_visit:.2f} years")    
