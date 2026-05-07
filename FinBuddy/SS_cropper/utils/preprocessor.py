import cv2

def preprocess_image(image, resize_dim=(1024, 1024)):
    # 1. Convert to grayscale
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # 2. Reduce noise
    blurred = cv2.GaussianBlur(gray, (3, 3), 0)

    # 3. (Optional) Adaptive threshold
    # thresh = cv2.adaptiveThreshold(blurred, 255,
    #                                cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
    #                                cv2.THRESH_BINARY, 11, 2)

    # 4. Resize to standard dimensions
    resized = cv2.resize(blurred, resize_dim)

    return resized
