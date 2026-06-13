###--------------------------------------------------------
# Author: Doodnauth Ramlakhan
# Date: 2026/06/13
# Program: Personal Fitness Tracker
# Level: Base Completed and Intermediate Attempted

# Test Cases:

# Running - 30 min - 320 cal -> 10.7 cal/min -> High
# Walking - 45 min - 180 cal -> 4.0 cal/min -> Low
# Cycling - 40 min - 300 cal - > 7.5 cal/min -> Moderate
###-------------------------------------------------------

# Function 1
def calories_per_minute(calories, duration):
    rate = calories / duration
    return round(rate, 1)


# Function 2
def get_intensity(rate):
    if rate < 5.0:
        return "Low"
    elif rate < 10.0:
        return "Moderate"
    else:
        return "High"
    

# Function 3
def calculate_total(values):
    total = 0
    for value in values:
        total += value
        return total

# Function 4
def calculate_average(values):
    total = calculate_total(values)
    average = total / len(values)
    return round(average, 1)

# Function 5
def find_best_workout(names, calories_list):
    best_index = 0
    for i in range(len(calories_list)):
        if calories_list[i] > calories_list[best_index]:
            return names[best_index]


### -----------Main Program-----------------------------------

print("Welcome to the Personal Fitness Tracker!")
print("Enter your workout details")
print("Type 'done' when finished.\n") 

# Paralell lists
workout_names = []
durations = []
calories_burned = []

while True:
    workout_name = input("Workout name:").strip()
    if workout_name.lower() == "done":
        break
    
    duration = int(input("Duration (minutes):"))
    calories = int(input("Calories burned:"))

# Store data
workout_names.append(workout_name)
durations.append(duration)
calories_burned.append(calories)

# Process workout
rate = calories_per_minute(calories, duration)
intensity = get_intensity(rate)

print(
    f"Result: {workout_name} | "
    f"{duration} min | "
    f"{calories} cal | "
    f"{rate} cal/min | "
    f"Intensity: {intensity}"
)

print()

# No workouts entered
if len(workout_names) == 0:
    print("\nNo workouts were logged.")
else:
    total_calories = calculate_total(calories_burned)
    average_calories = calculate_average(calories_burned)
    average_duration = calculate_average(durations)
    best_workout = find_best_workout(workout_names, calories_burned)

print("\n========= Session Summary =========")
print(f"Workouts logged : {len(workout_names)}")
print(f"Total calories : {total_calories}")
print(f"Avg calories : {average_calories}")
print(f"Avg duration : {average_duration} min")
print(f"Best workout : {best_workout}")
print("==================================================")

print("\nAll workouts logged. Great job being active!")


      




    

