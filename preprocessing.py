import cv2
import numpy as np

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


def convert_color(frame, grayscale = True):
    if grayscale:
        return cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    return frame

def convert_datatype(frame, dtype = "uint8"):
    return frame.astype(dtype)

def normalize_image(frame,normalize = False):
    if not normalize:
        return frame
    elif frame.dtype in ("float16", "float32"):
        return frame/frame.dtype.type(255)
    else:
        raise ValueError(
            "Normalization requires float16 or float32"
        )



def preprocess(frame, size=(96,96), strategy="center_crop", grayscale=True, dtype="uint8",normalize=False):
    # Resolution validation part
    if not isinstance(size, tuple) or len(size) != 2:
        raise ValueError("Size must be a tuple of (width, height)")

    width, height = size

    if type(width) is not int or type(height) is not int:
        raise ValueError("Width and height must be integers")

    if width <= 0 or height <= 0:
        raise ValueError("Width and height must be positive")
    
    # data type and configuration validation part
    if dtype not in ("uint8", "float16", "float32"):
        raise ValueError("Unsupported data type")

    if type(grayscale) is not bool:
        raise ValueError("Grayscale must be a Boolean")

    if type(normalize) is not bool:
        raise ValueError("Normalize must be a Boolean")

    if normalize and dtype == "uint8":
        raise ValueError("Normalization requires float16 or float32")
    
    strategies = {
        "direct_resize": direct_resize, 
        "center_crop": crop_center,
        "letterbox": letterbox_resize
    }
    if not isinstance(strategy, str) or strategy not in strategies:
        raise ValueError("Invalid resizing strategy")
    
    resized = strategies[strategy](frame, size=size)
    
    if not isinstance(frame, np.ndarray):
        raise ValueError("Input must be a NumPy array")

    if frame.size == 0:
        raise ValueError("Input image is empty")

    if frame.ndim != 3 or frame.shape[2] != 3:
        raise ValueError("Input must be a BGR image")

    if frame.dtype != np.uint8:
        raise ValueError("Input image must have uint8 data type")



    colored = convert_color(resized, grayscale)
    datatype_converted = convert_datatype(colored, dtype=dtype)
    output = normalize_image(datatype_converted, normalize=normalize)

    return output
        
    
