from PIL import Image
import numpy as np

img = Image.open("script/gallery.png")
print("Format:", img.format)
print("Mode:", img.mode)
print("Size:", img.size)
print("Info:", img.info)

arr = np.array(img)
print("Array shape:", arr.shape)
print("Array dtype:", arr.dtype)

# Check Red channel
R = arr[:, :, 0]
print("R min, max, mean:", R.min(), R.max(), R.mean())

# Check LSB of R channel
lsb_R = R & 1
print("LSB R mean:", lsb_R.mean())

# Let's extract bits in various orders
# row-major:
bits_row = lsb_R.flatten()
bytes_row = np.packbits(bits_row)
print("First 64 bytes (LSB row-major):", bytes(bytes_row[:64]))

# col-major:
bits_col = lsb_R.T.flatten()
bytes_col = np.packbits(bits_col)
print("First 64 bytes (LSB col-major):", bytes(bytes_col[:64]))
