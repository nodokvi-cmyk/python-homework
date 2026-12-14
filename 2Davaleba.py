# 1) triangle area + hypotenuse

print("triangle area and hypotenuse calculation")

a = int(input("Enter the length of 1st cathetus (a): "))
b = int(input("Enter the length of 2nd cathetus (b): "))

hypotenuse = (a**2 + b**2)**0.5
area = (a * b) / 2

print(f"Hypotenuse: {hypotenuse}; Area: {area}")

print()
# 2) seconds to time calculator

print("Seconds to time calculator")

seconds = int(input("Number of seconds:"))

hours = seconds // 3600
minutes_left = (seconds % 3600) // 60
seconds_left = seconds % 60

print(f"Time: {hours} Hr, {minutes_left} Min, {seconds_left} Sec")