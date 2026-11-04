"""
Mochi Taskbar - Kha Banh Video Model Extension
Implements transparent alpha-channel video looping character for Mochi.
- Active only when 'khabanh' breed/model is selected.
- Idle state (when app opens or when music stops): displays static frame f_0090.png on the taskbar.
- Active state (when music/audio is playing): loops dance video at 30 FPS.
- Interactive dragging: user can freely drag the character along the X axis on top of the taskbar.
- Preserves all original cat features and behaviors when another breed is selected.
"""
import os
import sys
import time
import ctypes
from ctypes import wintypes
from pathlib import Path

from PySide6.QtCore import QRectF, Qt
from PySide6.QtGui import QImage, QPainter, QIcon, QPixmap
import pet.art
import pet.app

# Find project root and frames directory dynamically
if os.environ.get("MOCHI_ROOT") and Path(os.environ["MOCHI_ROOT"]).exists():
    BASE_DIR = Path(os.environ["MOCHI_ROOT"])
else:
    # __file__ is inside <root>/Mochi.exe_extracted/pet/khabanh.py
    candidate = Path(__file__).resolve().parent.parent.parent
    if (candidate / "model" / "kha-banh" / "frames").exists() or (candidate / "assets" / "models" / "kha-banh" / "frames").exists():
        BASE_DIR = candidate
    elif Path(r"D:\REA-reverse-ws\Mochi-taskbar\model\kha-banh\frames").exists():
        BASE_DIR = Path(r"D:\REA-reverse-ws\Mochi-taskbar")
    else:
        BASE_DIR = Path.cwd()

if (BASE_DIR / "assets" / "models" / "kha-banh" / "frames").exists():
    FRAMES_DIR = BASE_DIR / "assets" / "models" / "kha-banh" / "frames"
else:
    FRAMES_DIR = BASE_DIR / "model" / "kha-banh" / "frames"
IDLE_FRAME_PATH = FRAMES_DIR / "f_0090.png"

class KhaBanhPlayer:
    _instance = None

    @classmethod
    def get_instance(cls):
        if cls._instance is None:
            cls._instance = KhaBanhPlayer()
        return cls._instance

    def __init__(self):
        self.frames = []
        self.idle_frame = None
        self.total_frames = 0
        self.start_time = None
        self.is_loaded = False
        self.is_dancing = False
        self._load_frames()

    def _load_frames(self):
        if not FRAMES_DIR.exists():
            return
            
        # Load idle frame f_0090.png
        if IDLE_FRAME_PATH.exists():
            img = QImage(str(IDLE_FRAME_PATH))
            if not img.isNull():
                self.idle_frame = img

        files = sorted([f for f in os.listdir(FRAMES_DIR) if f.lower().endswith('.png')])
        for f in files:
            img = QImage(str(FRAMES_DIR / f))
            if not img.isNull():
                self.frames.append(img)
        self.total_frames = len(self.frames)
        
        # Fallback for idle frame if specific file failed
        if self.idle_frame is None and self.frames:
            idx = 89 if len(self.frames) > 89 else 0
            self.idle_frame = self.frames[idx]

        self.is_loaded = (self.total_frames > 0)

    def get_frame(self):
        if not self.is_loaded:
            return None
            
        # If not dancing, always return static idle frame f_0090.png
        if not self.is_dancing:
            return self.idle_frame or (self.frames[0] if self.frames else None)
            
        # If dancing, loop at 30 FPS
        if self.start_time is None:
            self.start_time = time.time()
        elapsed = time.time() - self.start_time
        idx = int(elapsed * 30.0) % self.total_frames
        return self.frames[idx]

    def reset_timer(self):
        self.start_time = time.time()

def get_taskbar_top():
    try:
        r = wintypes.RECT()
        ctypes.windll.user32.SystemParametersInfoW(0x0030, 0, ctypes.byref(r), 0)
        return r.bottom
    except Exception:
        return 1032

def is_audio_active(pet_win):
    now = time.time()
    audio = getattr(pet_win, 'audio', None)
    
    # Check physical sound output on default endpoint
    sound_detected = False
    if audio:
        try:
            pk = audio.peak()
            # If sound level is above noise floor (0.003)
            if pk > 0.003:
                sound_detected = True
        except Exception:
            pass
            
    # Also check media playback sessions if audio meter is unavailable
    if not sound_detected:
        ms = getattr(pet_win, 'media_sessions', None)
        if ms and getattr(ms, 'playing', None):
            if audio:
                try:
                    if audio.peak() > 0.001:
                        sound_detected = True
                except Exception:
                    pass
            else:
                sound_detected = True

    if sound_detected:
        pet_win._kb_last_audio = now
        return True

    # Hold grace period of 0.8s to avoid stutter between drum beats
    last_time = getattr(pet_win, '_kb_last_audio', 0.0)
    if (now - last_time) < 0.8:
        return True

    return False

# Save original references
_orig_draw_cat = pet.art.draw_cat
_orig_set_size = pet.app.PetWindow.set_size
_orig_tick = pet.app.PetWindow.tick
_orig_apply_visibility = pet.app.PetWindow._apply_visibility
_orig_tray_icon = pet.app.tray_icon
_orig_mouse_press = pet.app.PetWindow.mousePressEvent
_orig_mouse_move = pet.app.PetWindow.mouseMoveEvent
_orig_mouse_release = pet.app.PetWindow.mouseReleaseEvent
_orig_set_breed = pet.art.set_breed

def hooked_draw_cat(p, cat):
    if pet.art.B.label == 'Khá Bảnh':
        player = KhaBanhPlayer.get_instance()
        frame = player.get_frame()
        if frame:
            p.drawImage(QRectF(0, 0, 120, 137), frame)
            return
    _orig_draw_cat(p, cat)

def hooked_tray_icon():
    if pet.art.B.label == 'Khá Bảnh':
        player = KhaBanhPlayer.get_instance()
        icon_img = player.idle_frame or (player.frames[0] if player.frames else None)
        if icon_img:
            pm = QPixmap.fromImage(icon_img)
            pm = pm.scaled(64, 64, Qt.KeepAspectRatio, Qt.SmoothTransformation)
            return QIcon(pm)
    return _orig_tray_icon()

def hooked_set_size(self, size):
    if self.cfg.get('breed') == 'khabanh':
        self.size_ = size
        self.cat.size = size
        w = int(120 * size)
        h = int(137 * size)
        self.setFixedSize(w, h)
        return
    _orig_set_size(self, size)

def hooked_mouse_press(self, e):
    if self.cfg.get('breed') == 'khabanh' and e.button() == Qt.LeftButton:
        self._kb_dragging = True
        self._kb_mouse_start_x = e.globalPosition().toPoint().x()
        self._kb_win_start_x = self.x()
        e.accept()
        return
    _orig_mouse_press(self, e)

def hooked_mouse_move(self, e):
    if self.cfg.get('breed') == 'khabanh' and getattr(self, '_kb_dragging', False):
        dx = e.globalPosition().toPoint().x() - getattr(self, '_kb_mouse_start_x', 0)
        new_x = getattr(self, '_kb_win_start_x', self.x()) + dx
        
        # Clamp within screen bounds
        r = wintypes.RECT()
        ctypes.windll.user32.SystemParametersInfoW(0x0030, 0, ctypes.byref(r), 0)
        max_x = max(0, r.right - self.width())
        self._kb_x = max(0, min(max_x, new_x))
        
        # Move immediately along the taskbar during drag
        tb_top = get_taskbar_top()
        y_pos = tb_top - self.height()
        self.move(int(self._kb_x), int(y_pos))
        e.accept()
        return
    _orig_mouse_move(self, e)

def hooked_mouse_release(self, e):
    if self.cfg.get('breed') == 'khabanh' and e.button() == Qt.LeftButton:
        if getattr(self, '_kb_dragging', False):
            self._kb_dragging = False
            e.accept()
            return
    _orig_mouse_release(self, e)

def hooked_tick(self):
    current_breed = self.cfg.get('breed')
    
    # Handle breed switch automatically
    if getattr(self, '_last_breed', None) != current_breed:
        self._last_breed = current_breed
        self.set_size(self.size_)
        self._apply_visibility()
        
    if current_breed == 'khabanh':
        active = is_audio_active(self)
        player = KhaBanhPlayer.get_instance()
        
        # State transition: idle -> dancing or dancing -> idle
        if active != player.is_dancing:
            player.is_dancing = active
            if active:
                player.reset_timer()

        # Always keep character visible on taskbar (both idle and dancing)
        if not self.isVisible() and not self.user_hidden and not self.hidden_fullscreen:
            self.show()
        
        # Position on top of taskbar
        tb_top = get_taskbar_top()
        win_h = self.height()
        win_w = self.width()
        y_pos = tb_top - win_h
        
        # Maintain or initialize horizontal position
        if not hasattr(self, '_kb_x'):
            r = wintypes.RECT()
            ctypes.windll.user32.SystemParametersInfoW(0x0030, 0, ctypes.byref(r), 0)
            self._kb_x = (r.right - r.left) // 2 - win_w // 2
        
        # Keep window placed at _kb_x position on taskbar
        if not getattr(self, '_kb_dragging', False):
            self.move(int(self._kb_x), int(y_pos))
        
        self.update()
        return

    # Normal cat mode
    _orig_tick(self)

def hooked_apply_visibility(self):
    if self.cfg.get('breed') == 'khabanh':
        if not self.user_hidden and not self.hidden_fullscreen:
            self.show()
        else:
            self.hide()
        return
    _orig_apply_visibility(self)

def install():
    # 1. Register 'khabanh' breed
    if 'khabanh' not in pet.art.BREEDS:
        pet.art.BREEDS['khabanh'] = pet.art.Breed(
            label='Khá Bảnh',
            fur=(0, 0, 0), light=(0, 0, 0), shade=(0, 0, 0), line=(0, 0, 0),
            iris=(0, 0, 0), nose=(0, 0, 0), ear='up', fluff=0.0, head=1.0, eye=1.0
        )
    
    # 2. Hook drawing & tray icon
    pet.art.draw_cat = hooked_draw_cat
    pet.app.tray_icon = hooked_tray_icon
    
    # 3. Hook PetWindow methods
    pet.app.PetWindow.set_size = hooked_set_size
    pet.app.PetWindow.tick = hooked_tick
    pet.app.PetWindow._apply_visibility = hooked_apply_visibility
    pet.app.PetWindow.mousePressEvent = hooked_mouse_press
    pet.app.PetWindow.mouseMoveEvent = hooked_mouse_move
    pet.app.PetWindow.mouseReleaseEvent = hooked_mouse_release

    # Preload frames in background
    KhaBanhPlayer.get_instance()
