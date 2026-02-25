import cv2

def grayscale(image):
    return cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

def blur(image):
    return cv2.GaussianBlur(image, (15, 15), 0)

def edge_detection(image):
    return cv2.Canny(image, 100, 200)