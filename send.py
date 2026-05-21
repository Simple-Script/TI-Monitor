from PIL import ImageGrab
import serial
import numpy as np
import cv2

ser = serial.Serial("COM5", 115200)

while True:
    img = ImageGrab.grab()

    frame = cv2.cvtColor(np.array(img), cv2.COLOR_RGB2BGR)

    frame = cv2.resize(frame, (160,120))

    rgb565 = []

    for y in range(120):
        for x in range(160):
            b,g,r = frame[y,x]

            value = ((r & 0xF8) << 8) | \
                    ((g & 0xFC) << 3) | \
                    (b >> 3)

            rgb565.append(value & 0xFF)
            rgb565.append(value >> 8)

    ser.write(bytearray(rgb565))
