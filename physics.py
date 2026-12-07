
import csv


# Load CSV data into a dictionary
data = {}


import os

with open(os.path.join(os.path.dirname(__file__), "elements.csv"), "r") as file:
    reader = csv.DictReader(file)
    for row in reader:
        # The actual key is the full header string, e.g., 'AtomicNumber,Element,MassNumber'
        # And its value is the full data string like '1,H,1'
        if row: # Ensure the row is not empty
            # Get the first (and usually only) key from the row dictionary
            actual_key = list(row.keys())[0]
            full_data_string = row[actual_key]
            parts = full_data_string.split(',')


            # Extract individual components
            atomic_number = int(parts[0])
            element = parts[1]
            mass = parts[2]


            data[atomic_number] = (element, mass)


print("=== ELEMENT LOOKUP SYSTEM (CSV VERSION) ===\n")


while True:
    user_input = input("Enter atomic number (or 'exit'): ")


    if user_input.lower() == "exit":
        print("Closing program...")
        break


    if not user_input.isdigit():
        print("Invalid input. Enter a number.\n")
        continue


    z = int(user_input)


    if z not in data:
        print("Atomic number not found.\n")
        continue


    element, mass = data[z]


    print(f"Element: {element}")
    print(f"Mass Number: {mass}\n")


    # Store user lookup in another CSV
    with open("lookup_results.csv", "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([z, element, mass])


    print("Saved to lookup_results.csv\n")
