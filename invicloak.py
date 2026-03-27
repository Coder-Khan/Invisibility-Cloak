import cv2
import numpy as np

# Initialize the webcam
cap = cv2.VideoCapture(0)

# Capture a background image (for invisibility effect)
print("Initializing background capture... Please stand still.")
ret, background = cap.read()

# Resize background to match frame size (in case of webcam resolution mismatch)
background = cv2.resize(background, (640, 480))

# Define the color range for the cloak (green in this case)
# You can change the range to fit the cloak's color
lower_green = np.array([35, 40, 40])  # Lower bound of green
upper_green = np.array([85, 255, 255])  # Upper bound of green

while True:
    # Capture each frame from the webcam
    ret, frame = cap.read()
    
    # Resize the frame to match background size
    frame = cv2.resize(frame, (640, 480))
    
    # Convert the frame to HSV (Hue, Saturation, Value) color space
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    
    # Create a mask that identifies the cloak color (green)
    mask = cv2.inRange(hsv, lower_green, upper_green)
    
    # Invert the mask (cloak area should be black, background should be white)
    mask_inv = cv2.bitwise_not(mask)
    
    # Mask the original frame with the inverse mask (keeping the areas that are not cloak)
    frame_no_cloak = cv2.bitwise_and(frame, frame, mask=mask_inv)
    
    # Mask the background with the mask (extracting the cloak from the background)
    background_no_cloak = cv2.bitwise_and(background, background, mask=mask)
    
    # Combine the two images: background where the cloak is, and the person where there is no cloak
    result = cv2.add(frame_no_cloak, background_no_cloak)
    
    # Show the result
    cv2.imshow("Invisible Cloak Effect", result)
    
    # Press 'q' to exit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release the webcam and close all OpenCV windows
cap.release()
cv2.destroyAllWindows()
