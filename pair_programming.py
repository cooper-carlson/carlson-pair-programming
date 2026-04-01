import numpy as np
# prompt: Changes coordinates from polar to Cartesian

def __main__():
    # take inputs in polar coordinates
    r = float(input("Enter the radius: "))
    theta = float(input("Enter the angle in degrees: "))

    # convert theta to radians for calculation
    theta_rad = np.radians(theta)

    # convert to Cartesian coordinates
    x = r * np.cos(theta_rad)
    y = r * np.sin(theta_rad)
    
    print(f"Cartesian coordinates: (x, y) = ({x}, {y})")

if __name__ == "__main__":
    __main__()