import cv2

def match_and_crop(image, template, threshold=0.8):
    img_gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    temp_gray = cv2.cvtColor(template, cv2.COLOR_BGR2GRAY)

    result = cv2.matchTemplate(img_gray, temp_gray, cv2.TM_CCOEFF_NORMED)
    _, max_val, _, max_loc = cv2.minMaxLoc(result)

    if max_val >= threshold:
        h, w = temp_gray.shape
        top_left = max_loc
        return image[top_left[1]:top_left[1]+h, top_left[0]:top_left[0]+w]
    return None

def match_with_multiple_refs(image, refs, threshold=0.8):
    for ref in refs:
        cropped = match_and_crop(image, ref, threshold)
        if cropped is not None:
            return cropped
    return None
