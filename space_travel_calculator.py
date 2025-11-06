import math

# --- Conversion helpers ---
def convert_years_to_seconds(years):
    return years * 365.25 * 24 * 60 * 60

def convert_seconds_to_years(seconds):
    return seconds / convert_years_to_seconds(1)

def convert_acceleration(acceleration_gforce):
    return acceleration_gforce * 9.8

# --- Newtonian calculations ---
def calculate_newtonian_time_flyby(acceleration, distance):
    return math.sqrt(2 * distance / acceleration)

def calculate_newtonian_time_visit(acceleration, distance):
    t_half = math.sqrt(distance / acceleration)
    return 2 * t_half

# --- Relativistic calculations ---
def calculate_relativistic_time_flyby(acceleration, distance):
    c = 3.0e8
    proper_time = (c / acceleration) * math.acosh((acceleration * distance) / (c**2) + 1)
    coordinate_time = (c / acceleration) * math.sinh(acceleration * proper_time / c)
    return proper_time, coordinate_time

def calculate_relativistic_time_visit(acceleration, distance):
    half_distance = distance / 2
    proper_half, coord_half = calculate_relativistic_time_flyby(acceleration, half_distance)
    return 2 * proper_half, 2 * coord_half

# --- Input parsing with defaults ---
def parse_visit_type(visit):
    visit = visit.strip().lower()
    if visit in ["fly-by", "flyby"]:
        return "fly-by"
    elif visit == "stop":
        return "stop"
    return "fly-by"

def parse_physics_type(physics):
    physics = physics.strip().lower()
    if physics in ["newtonian", "relativistic"]:
        return physics
    return "newtonian"

def parse_acceleration(acc):
    acc = acc.strip().lower()
    if acc.endswith("g"):
        try:
            val = float(acc[:-1])
            if val > 0:
                return val
        except ValueError:
            pass
    return 1.0

LY_IN_METERS = 9.4672833e15  # exact value

def parse_destination(dest):
    dest = dest.strip().lower()
    
    # Hardcode known destinations if needed
    known = {
        "alpha centauri": 4.1372e16,
        "vulcan": 16.5 * LY_IN_METERS,
        "polaris": 433 * LY_IN_METERS
    }
    if dest in known:
        return known[dest]
    
    # Numeric input
    parts = dest.split()
    if len(parts) == 2:
        try:
            value, unit = float(parts[0]), parts[1].lower()
            if unit in ["ly", "lightyears", "lightyear"]:
                return value * LY_IN_METERS
            elif unit in ["m", "meters"]:
                return value
        except ValueError:
            pass
    
    # Default to Alpha Centauri
    return known["alpha centauri"]

def format_scientific_trim(value, precision=5):
    s = f"{value:.{precision}e}"       # scientific notation with fixed precision
    mantissa, exponent = s.split('e')  # split into mantissa and exponent
    mantissa = mantissa.rstrip('0').rstrip('.')  # strip trailing zeros/dot
    return f"{mantissa}e{exponent}"

# --- Main calculator ---
def run_calculator():
    print("Welcome to the space travel calculator!")
    
    # --- Visit type ---
    visit = input('What type of visit would you like to make?  "fly-by" or "stop"?\n')
    visit = parse_visit_type(visit)
    print(f"Great choice to do a {visit} visit!")

    # --- Physics type ---
    physics = input('What type of physics would you like to use?  "newtonian" or "relativistic"?\n')
    physics = parse_physics_type(physics)
    print(f"You'll be using {physics} physics!")

    # --- Acceleration ---
    acc = input("What is your desired acceleration?\n")
    acceleration_g = parse_acceleration(acc)
    acceleration_mps2 = convert_acceleration(acceleration_g)
    print(f"Acceleration in meters per second squared is {acceleration_mps2}")

    # --- Destination ---
    dest = input("What is your desired destination?\nPlease enter one of the following [Alpha Centauri, Vulcan, Polaris]\nor a distance in either meters or light years.\n")
    distance_m = parse_destination(dest)
    # Use trimmed scientific notation to avoid rounding or extra zeros
    print(f"Distance to destination in meters is {format_scientific_trim(distance_m)}")

    # --- Calculate travel times ---
    if physics == "newtonian":
        if visit == "fly-by":
            t = calculate_newtonian_time_flyby(acceleration_mps2, distance_m)
        else:
            t = calculate_newtonian_time_visit(acceleration_mps2, distance_m)
        print(f"Newtonian physics {visit} travel time {convert_seconds_to_years(t):.2f} years")
    else:
        if visit == "fly-by":
            t_proper, t_coord = calculate_relativistic_time_flyby(acceleration_mps2, distance_m)
        else:
            t_proper, t_coord = calculate_relativistic_time_visit(acceleration_mps2, distance_m)
        print(f"Relativistic physics {visit} traveler perceived time {convert_seconds_to_years(t_proper):.2f} years")
        print(f"Relativistic physics {visit} observer perceived time {convert_seconds_to_years(t_coord):.2f} years")
        
# --- Run the calculator ---
if __name__ == "__main__":
    run_calculator()

