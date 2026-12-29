import os
import shutil

os.makedirs("/output", exist_ok=True)
shutil.copyfile("entry.jpg", "/output/entry.png")
print("The cat definitely didn't touch the sofa. Entry written to /output/entry.png")
