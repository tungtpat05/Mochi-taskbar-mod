import os
os.add_dll_directory(r'D:\REA-reverse-ws\Mochi-taskbar\Mochi.exe_extracted')
os.add_dll_directory(r'D:\REA-reverse-ws\Mochi-taskbar\Mochi.exe_extracted\PySide6')
os.add_dll_directory(r'D:\REA-reverse-ws\Mochi-taskbar\Mochi.exe_extracted\shiboken6')

import dis
import pet.app

print("=== mousePressEvent ===")
dis.dis(pet.app.PetWindow.mousePressEvent)

print("\n=== mouseMoveEvent ===")
dis.dis(pet.app.PetWindow.mouseMoveEvent)

print("\n=== mouseReleaseEvent ===")
dis.dis(pet.app.PetWindow.mouseReleaseEvent)

