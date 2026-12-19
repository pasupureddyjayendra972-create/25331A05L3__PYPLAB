import math

print("Value of pi:", math.pi)

number = 16
print("Square root of 16:", math.sqrt(number))

angle_deg = 60
angle_rad = math.radians(angle_deg) # cos() and sin() take radians

print("cos(60 degrees) =", math.cos(angle_rad))
print("sin(60 degrees) =", math.sin(angle_rad))

print("cos(60 degrees) rounded =", round(math.cos(angle_rad), 2))
print("sin(60 degrees) rounded =", round(math.sin(angle_rad), 2))
