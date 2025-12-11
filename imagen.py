# python pip install pillow
from PIL import ImageGrab 

screenshot = ImageGrab.grab()

screenshot.save("captura.png")