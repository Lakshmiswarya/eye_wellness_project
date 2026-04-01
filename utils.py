import time

start_time = time.time()

def check_eye_strain(blink_count, last_blink_time):
    current_time = time.time()

    if blink_count < 5:
        return "Low blink rate - Eye strain risk"

    if current_time - last_blink_time > 10:
        return "Not blinking - High strain"

    if current_time - start_time > 120:
        return "Take a break!"

    return "Normal"