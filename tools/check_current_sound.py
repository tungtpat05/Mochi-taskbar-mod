import os
import time

os.add_dll_directory(r'D:\REA-reverse-ws\Mochi-taskbar\Mochi.exe_extracted')
os.add_dll_directory(r'D:\REA-reverse-ws\Mochi-taskbar\Mochi.exe_extracted\PySide6')
os.add_dll_directory(r'D:\REA-reverse-ws\Mochi-taskbar\Mochi.exe_extracted\shiboken6')

import pet.sense

audio = pet.sense.AudioMeter()
ms = pet.sense.MediaSessions()
ms.start()
time.sleep(1.5)

print("Peak audio level:", audio.peak())
print("Media sessions playing:", ms.playing)

