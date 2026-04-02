import numpy as np
# prompt: Changes coordinates from polar to Cartesian

def convert_polar_to_cartesian(r, theta):
    # convert to Cartesian coordinates
    x = r * np.cos(theta)
    y = r * np.sin(theta)
    return x, y

# Example usage
r = 5
theta = np.radians(30)  # Convert degrees to radians
# I would put this in the function and prompt the user to enter defrees or radians
x, y = convert_polar_to_cartesian(r, theta)
print(f"Polar coordinates (r={r}, theta={theta} radians) convert to Cartesian coordinates (x={x}, y={y})")
# Use :.f to round to some amount of digits here for theta, x, and y