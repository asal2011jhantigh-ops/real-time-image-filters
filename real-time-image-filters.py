import matplotlib.pyplot as plt
import cv2
from matplotlib.ticker import MultipleLocator
from PIL import Image
import numpy as np


image = Image.open(r"C:\Users\USER\Downloads\test.jpeg")
image_array = np.array(image)

fig, ax = plt.subplots()

ax.imshow(image_array)

ax.xaxis.set_major_locator(MultipleLocator(50))
ax.yaxis.set_major_locator(MultipleLocator(50))

ax.grid(True)


image_array = image_array.astype(np.int64)


def Delicate(image_array):
    image_array[:, :, :] += 10
    image_array = np.clip(image_array, 0, 255)
    return image_array.astype(np.uint8)


def Grayscale(image_array):
    image_array = np.mean(image_array, axis=2)
    image_array = np.clip(image_array, 0, 255)
    return image_array.astype(np.uint8)


def Sunlight(image_array):
    image_array[:, :, :] += [25, 12, -10]
    image_array = np.clip(image_array, 0, 255)
    return image_array.astype(np.uint8)


def Afternoon(image_array):
    image_array[:, :, :] += [18, 8, -15]
    image_array = np.clip(image_array, 0, 255)
    return image_array.astype(np.uint8)


def Clarity(image_array):
    image_array[image_array <= 70] = 30
    image_array[image_array >= 230] = 250
    image_array = np.clip(image_array, 0, 255)
    return image_array.astype(np.uint8)


def Country(image_array):
    image_array[:, :, :] += [12, 5, -8]
    image_array = np.clip(image_array, 0, 255)
    return image_array.astype(np.uint8)


def Vintage(image_array):
    image_array[:, :, :] += [12, 4, -10]
    image_array = np.clip(image_array, 0, 255)
    return image_array.astype(np.uint8)


def red(image_array):
    image_array[:, :, 0] = 250
    return image_array.astype(np.uint8)


def green(image_array):
    image_array[:, :, 1] = 250
    return image_array.astype(np.uint8)


def blue(image_array):
    image_array[:, :, 2] = 250
    return image_array.astype(np.uint8)


def dark(image_array):
    strength = 100
    image_array[:, :, :] -= [strength, strength, strength]
    image_array = np.clip(image_array, 0, 255)
    return image_array.astype(np.uint8)


def light(image_array):
    strength = 100
    image_array[:, :, :] += [strength, strength, strength]
    image_array = np.clip(image_array, 0, 255)
    return image_array.astype(np.uint8)


def negative(image_array):

    temporary_array = 255 - image_array[:, :, :]

    image_array[:, :, :] = temporary_array

    return image_array.astype(np.uint8)


def quantize_image(image_array, target=5):

    def calculate_channel(channel):
        channel_copy = channel.copy()

        minimum, maximum = channel_copy.min(), channel_copy.max()
        step = (maximum - minimum) // target

        final_values = []

        for i in range(1, target + 1):
            selected_values = channel_copy[
                abs(channel_copy - (i * step)) <= 0.5
            ]
            final_values.append(float(np.mean(selected_values)))

        final_values = np.array(final_values)
        original_values = final_values.copy()

        level_count = len(final_values)

        final_values = final_values.reshape(1, 1, level_count)
        channel_copy = channel_copy[..., None]

        differences = np.abs(channel_copy - final_values)
        closest_indices = np.argmin(differences, axis=2)

        mapped_values = original_values[closest_indices]

        return mapped_values

    red_channel = calculate_channel(image_array[:, :, 0])
    green_channel = calculate_channel(image_array[:, :, 1])
    blue_channel = calculate_channel(image_array[:, :, 2])

    result = np.stack([red_channel, green_channel, blue_channel], axis=2)

    result = result.astype(np.uint8)

    return result


selected_filter = "quantize_image"

camera = cv2.VideoCapture(0)

print(camera.isOpened())

filter_name = selected_filter

camera = cv2.VideoCapture(0)

while True:
    success, frame = camera.read()

    if not success:
        break

    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    filtered_frame = globals()[filter_name](
        rgb_frame.astype(np.int64)
    )

    bgr_frame = cv2.cvtColor(
        filtered_frame,
        cv2.COLOR_RGB2BGR
    )

    cv2.imshow("Camera Filter", bgr_frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

camera.release()
cv2.destroyAllWindows()