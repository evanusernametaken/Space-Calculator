# check_inputs.py

def ly_to_meters(ly): return ly * 9.467e15
def g_to_mps2(g): return g * 9.8

def get_visit_type():
    visit = input('What type of visit would you like to make?  "fly-by" or "stop"?\n').strip().lower()
    if visit in ["fly-by", "flyby"]:
        print("Great choice to do a fly-by visit!")
    elif visit == "stop":
        print("Great choice to do a stop visit!")
    else:
        print("Invalid visit type entered.")

def get_physics_type():
    physics = input('What type of physics would you like to use?  "newtonian" or "relativistic"?\n').strip().lower()
    messages = {
        "newtonian": "You'll be using newtonian physics!",
        "relativistic": "You'll be using relativistic physics!"
    }
    print(messages.get(physics, "Invalid physics type entered."))

def get_acceleration():
    acc = input("What is your desired acceleration?\n").strip().lower()
    if acc.endswith("g"):
        try:
            g_val = float(acc[:-1])
            if g_val > 0:
                print(f"Acceleration in meters per second squared is {g_to_mps2(g_val):.1f}")
                return
        except ValueError: pass
    print("Invalid acceleration entered.")

def get_destination():
    print("What is your desired destination?\nPlease enter one of the following [Alpha Centauri, Vulcan, Polaris]\nor a distance in either meters or light years.")
    dest = input().strip().lower()
    known = {"alpha centauri": 4.37, "vulcan": 16.5, "polaris": 433}

    if dest in known:
        print(f"Distance to destination in meters is {ly_to_meters(known[dest]):g}")
        return

    parts = dest.split()
    if len(parts) == 2:
        try:
            value, unit = float(parts[0]), parts[1].lower()
            if unit in ["ly", "lightyears"]:
                print(f"Distance to destination in meters is {ly_to_meters(value):g}")
                return
            if unit in ["m", "meters"]:
                print(f"Distance to destination in meters is {value:g}")
                return
        except ValueError: pass
    print("Invalid destination entered.")

def main():
    print("Welcome to the space travel calculator!")
    get_visit_type()
    get_physics_type()
    get_acceleration()
    get_destination()

if __name__ == "__main__":
    main()
