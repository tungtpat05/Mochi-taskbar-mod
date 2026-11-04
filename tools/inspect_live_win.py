import ctypes
from ctypes import wintypes
import psutil

p = psutil.Process(28084)
print('Process name:', p.name(), 'status:', p.status())
threads = [t.id for t in p.threads()]
print('Threads:', threads)

EnumThreadWindows = ctypes.windll.user32.EnumThreadWindows
GetWindowRect = ctypes.windll.user32.GetWindowRect
IsWindowVisible = ctypes.windll.user32.IsWindowVisible
GetWindowTextW = ctypes.windll.user32.GetWindowTextW
GetClassNameW = ctypes.windll.user32.GetClassNameW

def cb(hwnd, lparam):
    r = wintypes.RECT()
    GetWindowRect(hwnd, ctypes.byref(r))
    vis = IsWindowVisible(hwnd)
    t = ctypes.create_unicode_buffer(256)
    GetWindowTextW(hwnd, t, 256)
    c = ctypes.create_unicode_buffer(256)
    GetClassNameW(hwnd, c, 256)
    print(f'  HWND: {hwnd}, Vis: {vis}, Rect: ({r.left}, {r.top}, {r.right}, {r.bottom}), Class: \"{c.value}\", Title: \"{t.value}\"')
    return True

WNDENUMPROC = ctypes.WINFUNCTYPE(ctypes.c_bool, wintypes.HWND, wintypes.LPARAM)
for tid in threads:
    EnumThreadWindows(tid, WNDENUMPROC(cb), 0)

