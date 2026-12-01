import cv2


def direct_resize(frame, size=(96, 96)):
    return cv2.resize(frame, size, interpolation = cv2.INTER_AREA)

def crop_center(frame, size=(96, 96)):
    h, w = frame.shape[:2]
    new_w, new_h = size

    input_frame_aspect_ratio = w / h
    output_frame_aspect_ratio = new_w / new_h

    if input_frame_aspect_ratio > output_frame_aspect_ratio:
        crop_h = h
        crop_w = max(1, int(crop_h * output_frame_aspect_ratio))

    else:
        crop_w = w
        crop_h = max(1, int(crop_w / output_frame_aspect_ratio))

    start_x = (w - crop_w) // 2
    start_y = (h - crop_h) // 2

    cropped_frame = frame[
        start_y:start_y + crop_h,
        start_x:start_x + crop_w
    ]

    return cv2.resize(
        cropped_frame,
        size,
        interpolation=cv2.INTER_AREA
    )

def letterbox_resize(frame, size=(96, 96)):
    h, w = frame.shape[:2]
    target_w, target_h = size

    scale = min(target_w / w, target_h / h)

    new_width = max(1, round(w * scale))
    new_height = max(1, round(h * scale))

    pad_width = target_w - new_width
    pad_height = target_h - new_height

    left = pad_width // 2
    right = pad_width - left
    top = pad_height // 2
    bottom = pad_height - top

    resized_frame = cv2.resize(frame, (new_width, new_height), interpolation=cv2.INTER_AREA)

    letterboxed_frame = cv2.copyMakeBorder(resized_frame, top, bottom, left, right, cv2.BORDER_CONSTANT, value=[0, 0, 0])
    
    return letterboxed_frame


        
    
