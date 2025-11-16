# Object Colour Sorting Script
# object sorting by color for manufacturing
# This script detects the color of an object in an image and sorts it into bins based on its color.
#
#
#
# 
import cv2
import numpy as np

# Load the image
img = cv2.imread("object.jpg")
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

# Color ranges
colors = {
    "RED": ([0, 120, 70], [10, 255, 255]),
    "GREEN": ([36, 25, 25], [70, 255, 255]),
    "BLUE": ([94, 80, 2], [126, 255, 255])
}

# Detect color
max_pixels = 0
detected_color = "UNKNOWN"

for color, (lower, upper) in colors.items():
    mask = cv2.inRange(hsv, np.array(lower), np.array(upper))
    pixels = cv2.countNonZero(mask)
    
    if pixels > max_pixels:
        max_pixels = pixels
        detected_color = color

# Sorting decision
if detected_color == "RED":
    print("Object is RED → Send to RED bin")
elif detected_color == "GREEN":
    print("Object is GREEN → Send to GREEN bin")
elif detected_color == "BLUE":
    print("Object is BLUE → Send to BLUE bin")
else:
    print("Color not detected clearly")