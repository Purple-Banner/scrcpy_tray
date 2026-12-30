import base64
import ctypes
import winreg
from ctypes import wintypes
import json
import os
import re
import subprocess
import sys
import tempfile
import threading
import time
import math

ICON_BASE64 = "iVBORw0KGgoAAAANSUhEUgAAAEAAAABACAYAAACqaXHeAAAAAXNSR0IArs4c6QAAAARnQU1BAACxjwv8YQUAAAAJcEhZcwAADsMAAA7DAcdvqGQAAAeUSURBVHhe7ZpLbBvHGcf/fD8lPiRRpi1RL1u2ZFmBYwmuD4nVpGmVFoWLOqkvRYCgFzcoisKnIC0ERzkESBMfaqAGcmgCH5PGuRUwUrRBm0ts1zYKqInsxJYVV5JFkRTfXO6S22+WIymMlhJ3qbCSzZ+w2PlmqHn8d/abb3YXDRo0aNDgEcbAz+sITfzGYoDxuAz4edaOhAYYoTH8Y3bynMizylAVIDRxxk8Ff6Xk4VLOjueKbMCzs6+ei3J7FVUBuibO/C4p5F7L5vMoyqTfDsZgMMBltcFts712b/LcBM9excjPZSRzueG0IOz4wTNkGkNKyLEx7edZZagKkBFyqvk7GRqTiSfLUB0oqVbROe5UKo3pobvSWmkIwM+PLA0B+PmRpSEAP2vG7bMjuNcHs1V1ea0LrG3WB9YXvegSgDX6vReHcewn/XjqhSFY7WZeUj8s1ObTLxxS+vD9XzyGQJeHl2hDlwCBfg++KkTxuTCPtDuPQ98N8ZL6ceh4J1JugfqwgHtiBMEBHy/Rhi4B5hZiyBTzYDuFaCGN5gMuZVbUi46BFngG3UrbMv2xvswvLfNSbegSIHw9DmFpbXu9IMUxPN4Fq2PzW4Hdt56AE+09Huzp9ysHS7O8avwJa2Pg+B4sSgmeA+TCeYRvxLmlDdX42PbrFz+A0fhTbqri2GVD18kADMZSFW6jDfLtIq795UvFXsFkMWJXrxfBPh/8QTfcXnJYG+w0MgkBD2biWLwXx8KdZRTEIi8pceSHvTDsMyJNV50hF2XMvPdAEWFDisVLwh/eOcmtVVQlNx89fIo20gPcVEVKFdhmG66OkgfOywW0BNwQYxKSkSxcNFB2n46M96FzsAWWFjMyVhHRYhqRQgphKYlwgR0pZSrHi1llKhetMjztLvQcaEP/aBB2txXJWA5iTkJosBXBoz7EChmlTUb0ehLx6TS3NkCWPyt8evM9bq2iWwBG5r8CmnocMLtK1aSKAvr7gmj2OXDkB72wBayIyGnM0y2yTAPMynlFqAKKiv9YgaVZXl6WkKHfJOi3ERJFNBTQuqsZA0f2KEKEDrdhAYnV/80uCJj7KFqqYDMqCKA7Dlhh/u9RyIW1HiwZU2g76MUsrRLMO7MrWz7c6mDOLV7IKnWwIzDkQdSaXq2LtTn/N2qbboFaqFmA3GIeS1fWHFCaZsEsdZhN562C1TUrRsvqjFxPQIioPufURM0CGE0GNLc6uVU/PH4njOaau1+bAGwFGPlRH0IDrTynfnTsb8Eotb2yCumlJgGGnuyEq8+OB19bk+sFa9PVa8djT3fxHH3oFqB7uA3tj3spCKr/4Fdgq0vbIQ9CQ/pnoC4BHE1W7H9yD+bF8ujrmKMP73ecxtWe3+KN9ufgN7l4iX5YHW+1/wxXqM5LnS/hqKOHl5S4L8Yw9ExI6ZMedAlwkKb+ojFZtryxjr7Z/jz2WgMwG0x4xjWIl1uf5aX6mWj7MZ5yHYCF6uyxtOKPwZ/DZyp3uguFBA4+0cktbWgWwL+bwtl9DuTk8iXooG03nMbyqzDmVH0XoYljjl6eKmGkOHrY1sGtEizAcu23w7tL+4zTLEDP4wEsUQj7Teay61674W7qAU/p56vMEk+tcT8b4ak1WGjN+qYVTQLYXBY4yesXVCK7W8k5/OnLj7hFAZGUwxufX+KWfn7/2YfISAK3gLdvX8at1By31mA9cvc7lD5qQdNukHn+pjEXJLl8h7ZC7osw+YA27Ha04N+xGSQ9MiztzbxUH+JiEnbaYI349yIsxPEfYR72XvL6tBH7Jia6nplPsrhzQ2XmVdgNapoBzX3OioNn2PtacdeexCfCF0gFTDUPnmEJNEEI2PBPqnPatgxbd4vq4BlsQ+UKaXs+WLUArE1bcJOlhn7EOmzt8MHs3brw2OxzKnVa2twwmDbusrPTRt2oPjqsWgD25DVvlri1fckaRbh8Nm5tTtUC2Jotyl5+uyNSH+2e6oOiqgXYCYNfQZCq3yZXLUDiXgbLUykUpdoeQHybFEUZkX8lkLyf5Tmbo+otZmZmPjCbzWXLIPvUJBKJ0GpSeRXYDphMJvh8PlrFy6+tJEmXuru71y2DVQvAYCLk81v3pGerYd7fYrGorgJaBXifBHiOmw8FJMCfSYDnubmKqg9Ip9N3efKhIZPJzPJkGaoCnDp16m36h9vc3PHQWG5NTk6+w80yKoVMbjr2nT9//jter7eqeJYcz0m6/0a5+a0iiuKnsVjsQ25uSCKRSJ09e/ZKOByeInPtjQqnkgAMJgL7TnjTF37j4+P+06dPf0zOp/ZHQFVAzli6cOHCscuXL6/fg6+Hha9s/6z6+mgjAarm2rVr7BPUV0tW3Xh9ZGTkFZ7WTc0CXL16tZWu/B1KNpVy6oZIM2H36Ojo+icmGqg6EqwEDf4lOtV78AwLtX2Gp3VTswDEr/j5/8Ev+Vk3NQtAofFWiKgLarvml4M1d35qauoC3Yt13yqyNqenp9/lpm62YhXoOXHixMDY2NggbUTq8s0chbXSzZs371y8ePEGmTOlXH1syTJItNPBnoFtVX2bwfbkKTrYCrB99+cNGjRosL0B/gc+xqv7xu/rqgAAAABJRU5ErkJggg=="

if getattr(sys, "frozen", False):
    BASE_DIR = os.path.dirname(os.path.abspath(sys.executable))
else:
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))

SCRCPY_PATH = os.path.join(BASE_DIR, "scrcpy.exe")
ADB_PATH = os.path.join(BASE_DIR, "adb.exe")
CONFIG_PATH = os.path.join(BASE_DIR, "scrcpy_tray.json")
user32 = ctypes.WinDLL("user32", use_last_error=True)
kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
shell32 = ctypes.WinDLL("shell32", use_last_error=True)
gdi32 = ctypes.WinDLL("gdi32", use_last_error=True)
comctl32 = ctypes.WinDLL("comctl32", use_last_error=True)
ole32 = ctypes.WinDLL("ole32", use_last_error=True)

COLOR_SLIDERS = [
    ("brightness", "Яркость", -50, 50, 0, "%"),
    ("contrast", "Контрастность", 50, 150, 100, "%"),
    ("saturation", "Насыщенность", 0, 200, 100, "%"),
    ("gamma", "Гамма", 50, 150, 100, "%"),
    ("hue", "Тон", -180, 180, 0, "°"),
]

ID_SETTINGS = 1005

try:
    user32.SetProcessDPIAware()
except Exception:
    pass

def get_monitor_size():
    w = user32.GetSystemMetrics(0)
    h = user32.GetSystemMetrics(1)
    return (w, h) if (w > 0 and h > 0) else (1920, 1080)

MON_W, MON_H = get_monitor_size()
MON_RATIO = MON_W / MON_H
MON_LABEL = f"Экран ({MON_W}x{MON_H})"

ASPECT_RATIOS = [
    ("auto", "Авто (оригинал)", 0.0),
    ("screen", MON_LABEL, MON_RATIO),
    ("16:9", "16:9", 16 / 9),
    ("21:9", "21:9", 21 / 9),
    ("16:10", "16:10", 16 / 10),
    ("4:3", "4:3", 4 / 3),
]

LRESULT = ctypes.c_ssize_t
WPARAM = ctypes.c_size_t
LPARAM = ctypes.c_ssize_t

user32.DefWindowProcW.argtypes = [wintypes.HWND, wintypes.UINT, WPARAM, LPARAM]
user32.DefWindowProcW.restype = LRESULT

WNDPROCTYPE = ctypes.WINFUNCTYPE(
    LRESULT, wintypes.HWND, wintypes.UINT, WPARAM, LPARAM
)

SW_HIDE = 0
SW_SHOW = 5
SW_MAXIMIZE = 3
SWP_NOSIZE = 0x0001
SWP_NOMOVE = 0x0002
SWP_NOZORDER = 0x0004
SWP_NOACTIVATE = 0x0010
SWP_SHOWWINDOW = 0x0040

HWND_TOPMOST = -1
HWND_NOTOPMOST = -2

WM_USER = 0x0400
WM_TRAYICON = WM_USER + 1
WM_COMMAND = 0x0111
WM_DESTROY = 0x0002
WM_ACTIVATE = 0x0006
WM_LBUTTONUP = 0x0202
WM_RBUTTONUP = 0x0205
WM_LBUTTONDBLCLK = 0x0203

WA_INACTIVE = 0

NIF_MESSAGE = 0x00000001
NIF_ICON = 0x00000002
NIF_TIP = 0x00000004
NIM_ADD = 0x00000000
NIM_DELETE = 0x00000002

TPM_LEFTALIGN = 0x0000
TPM_BOTTOMALIGN = 0x0020
TPM_RIGHTBUTTON = 0x0002
MF_STRING = 0x00000000
MF_POPUP = 0x00000010
MF_SEPARATOR = 0x00000800
MF_CHECKED = 0x00000008
MF_UNCHECKED = 0x00000000
MF_BYCOMMAND = 0x00000000
SC_CLOSE = 0xF060

WS_POPUP = 0x80000000
WS_VISIBLE = 0x10000000
WS_EX_TOPMOST = 0x00000008
WS_EX_TOOLWINDOW = 0x00000080

ID_TOGGLE_CONSOLE = 1001
ID_EXIT = 1002
ID_TOGGLE_VSYNC = 1003
ID_TOGGLE_NO_VIDEO = 1004
ID_RES_BASE = 2000

class GUID(ctypes.Structure):
    _fields_ = [
        ("Data1", wintypes.DWORD),
        ("Data2", wintypes.WORD),
        ("Data3", wintypes.WORD),
        ("Data4", wintypes.BYTE * 8),
    ]

    @classmethod
    def from_string(cls, s):
        s = s.strip("{}")
        p = s.split("-")
        d4 = bytes.fromhex(p[3] + p[4])
        return cls(
            int(p[0], 16),
            int(p[1], 16),
            int(p[2], 16),
            (wintypes.BYTE * 8)(*d4),
        )

CLSID_MMDeviceEnumerator = GUID.from_string("{BCDE0395-E52F-467C-8E3D-C4579291692E}")
IID_IMMDeviceEnumerator = GUID.from_string("{A95664D2-9614-4F35-A746-DE8DB63617E6}")
IID_IAudioSessionManager2 = GUID.from_string("{77AA99A0-1BD6-484F-8BC7-2C654C9A9B6F}")
IID_IAudioSessionControl2 = GUID.from_string("{BFB7FF88-7239-4FC9-8FA2-07C950BE9C6D}")
IID_ISimpleAudioVolume = GUID.from_string("{87CE5498-68D6-44E5-9215-6DA47EF883D8}")

def _com_call(ptr, index, restype, *argtypes_and_args):
    vtbl = ctypes.cast(ptr, ctypes.POINTER(ctypes.POINTER(ctypes.c_void_p))).contents
    argtypes = [ctypes.c_void_p] + [a[0] for a in argtypes_and_args]
    args = [ptr] + [a[1] for a in argtypes_and_args]
    fn = ctypes.WINFUNCTYPE(restype, *argtypes)(vtbl[index])
    return fn(*args)

def set_process_audio_volume(target_pid, percent):
    if not target_pid:
        return
    win_vol = min(1.0, max(0.0, percent / 100.0))
    muted = 1 if percent == 0 else 0

    ole32.CoInitialize(None)
    try:
        enum_ptr = ctypes.c_void_p()
        if ole32.CoCreateInstance(
            ctypes.byref(CLSID_MMDeviceEnumerator), None, 1,
            ctypes.byref(IID_IMMDeviceEnumerator), ctypes.byref(enum_ptr)
        ) != 0 or not enum_ptr:
            return

        dev_ptr = ctypes.c_void_p()
        if _com_call(
            enum_ptr, 4, ctypes.c_long,
            (ctypes.c_int, 0), (ctypes.c_int, 0),
            (ctypes.POINTER(ctypes.c_void_p), ctypes.byref(dev_ptr))
        ) == 0 and dev_ptr:
            mgr_ptr = ctypes.c_void_p()
            if _com_call(
                dev_ptr, 3, ctypes.c_long,
                (ctypes.POINTER(GUID), ctypes.byref(IID_IAudioSessionManager2)),
                (wintypes.DWORD, 1), (ctypes.c_void_p, None),
                (ctypes.POINTER(ctypes.c_void_p), ctypes.byref(mgr_ptr))
            ) == 0 and mgr_ptr:
                sess_enum = ctypes.c_void_p()
                if _com_call(
                    mgr_ptr, 5, ctypes.c_long,
                    (ctypes.POINTER(ctypes.c_void_p), ctypes.byref(sess_enum))
                ) == 0 and sess_enum:
                    count = ctypes.c_int()
                    _com_call(sess_enum, 3, ctypes.c_long, (ctypes.POINTER(ctypes.c_int), ctypes.byref(count)))
                    for i in range(count.value):
                        ctrl = ctypes.c_void_p()
                        if _com_call(sess_enum, 4, ctypes.c_long, (ctypes.c_int, i), (ctypes.POINTER(ctypes.c_void_p), ctypes.byref(ctrl))) == 0 and ctrl:
                            ctrl2 = ctypes.c_void_p()
                            if _com_call(ctrl, 0, ctypes.c_long, (ctypes.POINTER(GUID), ctypes.byref(IID_IAudioSessionControl2)), (ctypes.POINTER(ctypes.c_void_p), ctypes.byref(ctrl2))) == 0 and ctrl2:
                                pid = wintypes.DWORD()
                                _com_call(ctrl2, 14, ctypes.c_long, (ctypes.POINTER(wintypes.DWORD), ctypes.byref(pid)))
                                if pid.value == target_pid:
                                    vol_if = ctypes.c_void_p()
                                    if _com_call(ctrl, 0, ctypes.c_long, (ctypes.POINTER(GUID), ctypes.byref(IID_ISimpleAudioVolume)), (ctypes.POINTER(ctypes.c_void_p), ctypes.byref(vol_if))) == 0 and vol_if:
                                        _com_call(vol_if, 3, ctypes.c_long, (ctypes.c_float, win_vol), (ctypes.c_void_p, None))
                                        _com_call(vol_if, 5, ctypes.c_long, (wintypes.BOOL, muted), (ctypes.c_void_p, None))
                                        _com_call(vol_if, 2, ctypes.c_ulong)
                                _com_call(ctrl2, 2, ctypes.c_ulong)
                            _com_call(ctrl, 2, ctypes.c_ulong)
                    _com_call(sess_enum, 2, ctypes.c_ulong)
                _com_call(mgr_ptr, 2, ctypes.c_ulong)
            _com_call(dev_ptr, 2, ctypes.c_ulong)
        _com_call(enum_ptr, 2, ctypes.c_ulong)
    except Exception:
        pass
    finally:
        ole32.CoUninitialize()

class WNDCLASS(ctypes.Structure):
    _fields_ = [
        ("style", wintypes.UINT),
        ("lpfnWndProc", WNDPROCTYPE),
        ("cbClsExtra", ctypes.c_int),
        ("cbWndExtra", ctypes.c_int),
        ("hInstance", wintypes.HINSTANCE),
        ("hIcon", wintypes.HICON),
        ("hCursor", wintypes.HANDLE),
        ("hbrBackground", wintypes.HBRUSH),
        ("lpszMenuName", wintypes.LPCWSTR),
        ("lpszClassName", wintypes.LPCWSTR),
    ]

class NOTIFYICONDATA(ctypes.Structure):
    _fields_ = [
        ("cbSize", wintypes.DWORD),
        ("hWnd", wintypes.HWND),
        ("uID", wintypes.UINT),
        ("uFlags", wintypes.UINT),
        ("uCallbackMessage", wintypes.UINT),
        ("hIcon", wintypes.HICON),
        ("szTip", wintypes.WCHAR * 128),
        ("dwState", wintypes.DWORD),
        ("dwStateMask", wintypes.DWORD),
        ("szInfo", wintypes.WCHAR * 256),
        ("uTimeout", wintypes.UINT),
        ("szInfoTitle", wintypes.WCHAR * 64),
        ("dwInfoFlags", wintypes.DWORD),
    ]

class POINT(ctypes.Structure):
    _fields_ = [("x", ctypes.c_long), ("y", ctypes.c_long)]

class RECT(ctypes.Structure):
    _fields_ = [
        ("left", ctypes.c_long),
        ("top", ctypes.c_long),
        ("right", ctypes.c_long),
        ("bottom", ctypes.c_long),
    ]

class PAINTSTRUCT(ctypes.Structure):
    _fields_ = [
        ("hdc", wintypes.HDC),
        ("fErase", wintypes.BOOL),
        ("rcPaint", RECT),
        ("fRestore", wintypes.BOOL),
        ("fIncUpdate", wintypes.BOOL),
        ("rgbReserved", ctypes.c_byte * 32),
    ]

def create_hicon_from_png_base64(b64_str):
    png_data = base64.b64decode(b64_str)
    ico_header = (
        b"\x00\x00\x01\x00\x01\x00\x40\x40\x00\x00\x01\x00\x20\x00"
        + len(png_data).to_bytes(4, "little")
        + (22).to_bytes(4, "little")
    )
    ico_data = ico_header + png_data

    fd, temp_path = tempfile.mkstemp(suffix=".ico")
    os.write(fd, ico_data)
    os.close(fd)

    hicon = user32.LoadImageW(None, temp_path, 1, 0, 0, 0x00000010 | 0x00008000)
    try:
        os.remove(temp_path)
    except OSError:
        pass
    return hicon

def get_windows_theme_colors():
    is_dark = False
    accent_bgr = 0x00D47800
    try:
        key = winreg.OpenKey(
            winreg.HKEY_CURRENT_USER,
            r"Software\Microsoft\Windows\CurrentVersion\Themes\Personalize",
        )
        val, _ = winreg.QueryValueEx(key, "AppsUseLightTheme")
        winreg.CloseKey(key)
        is_dark = (val == 0)
    except Exception:
        pass

    got_accent = False
    try:
        dwmapi = ctypes.WinDLL("dwmapi")
        pcr_color = wintypes.DWORD(0)
        pf_opaque = wintypes.BOOL(0)
        if dwmapi.DwmGetColorizationColor(ctypes.byref(pcr_color), ctypes.byref(pf_opaque)) == 0:
            argb = pcr_color.value
            r = (argb >> 16) & 0xFF
            g = (argb >> 8) & 0xFF
            b = argb & 0xFF
            accent_bgr = (b << 16) | (g << 8) | r
            got_accent = True
    except Exception:
        pass

    if not got_accent:
        try:
            dwm_key = winreg.OpenKey(
                winreg.HKEY_CURRENT_USER,
                r"Software\Microsoft\Windows\DWM",
            )
            raw_accent, _ = winreg.QueryValueEx(dwm_key, "AccentColor")
            winreg.CloseKey(dwm_key)
            accent_bgr = raw_accent & 0x00FFFFFF
        except Exception:
            pass

    r = accent_bgr & 0xFF
    g = (accent_bgr >> 8) & 0xFF
    b = (accent_bgr >> 16) & 0xFF
    luma = 0.299 * r + 0.587 * g + 0.114 * b

    if is_dark and luma < 110:
        fg_col = 0x00FFFFFF
    elif not is_dark and luma > 155:
        fg_col = 0x001A1A1A
    else:
        fg_col = accent_bgr

    return is_dark, fg_col

class NativeVolumePopup:
    def __init__(self, app):
        self.app = app
        self.hwnd = None
        self.registered = False
        self.dragging = False
        self.class_name = "ScrcpyVolPopupWnd"
        self.wnd_proc_cb = WNDPROCTYPE(self.wnd_proc)
        self.font = gdi32.CreateFontW(
            -15, 0, 0, 0, 500, 0, 0, 0, 1, 0, 0, 5, 0, "Segoe UI"
        )

    def _register(self, hinst):
        if self.registered:
            return
        wc = WNDCLASS()
        wc.style = 0x0002 | 0x0001
        wc.lpfnWndProc = self.wnd_proc_cb
        wc.hInstance = hinst
        wc.hCursor = user32.LoadCursorW(None, 32512)
        wc.lpszClassName = self.class_name
        user32.RegisterClassW(ctypes.byref(wc))
        self.registered = True

    def toggle(self):
        if self.hwnd and user32.IsWindow(self.hwnd):
            user32.DestroyWindow(self.hwnd)
            self.hwnd = None
            return
        self.show()

    def show(self):
        hinst = kernel32.GetModuleHandleW(None)
        self._register(hinst)
        self.dragging = False

        pt = POINT()
        user32.GetCursorPos(ctypes.byref(pt))
        w, h = 240, 74
        x = max(10, min(pt.x - w // 2, MON_W - w - 10))
        y = max(10, min(pt.y - h - 18, MON_H - h - 45))

        self.hwnd = user32.CreateWindowExW(
            WS_EX_TOPMOST | WS_EX_TOOLWINDOW,
            self.class_name,
            "Громкость",
            WS_POPUP | WS_VISIBLE,
            x,
            y,
            w,
            h,
            self.app.hwnd,
            None,
            hinst,
            None,
        )

        try:
            dwmapi = ctypes.WinDLL("dwmapi")
            pref = ctypes.c_int(2)
            dwmapi.DwmSetWindowAttribute(
                self.hwnd, 33, ctypes.byref(pref), ctypes.sizeof(pref)
            )
        except Exception:
            pass

        user32.SetForegroundWindow(self.hwnd)
        user32.InvalidateRect(self.hwnd, None, False)

    def _val_from_x(self, mouse_x):
        pad = 22
        track_w = 240 - pad * 2
        rel = max(0.0, min(1.0, (mouse_x - pad) / float(track_w)))
        return int(round(rel * 100))

    def _paint(self, hwnd):
        ps = PAINTSTRUCT()
        hdc = user32.BeginPaint(hwnd, ctypes.byref(ps))

        rc = RECT()
        user32.GetClientRect(hwnd, ctypes.byref(rc))
        w, h = rc.right, rc.bottom

        mem_dc = gdi32.CreateCompatibleDC(hdc)
        mem_bmp = gdi32.CreateCompatibleBitmap(hdc, w, h)
        old_bmp = gdi32.SelectObject(mem_dc, mem_bmp)

        bg_col = 0x00242424
        border_col = 0x003D3D3D
        text_col = 0x00FFFFFF
        track_bg = 0x00454545
        accent_col = 0x00D47800

        bg_brush = gdi32.CreateSolidBrush(bg_col)
        user32.FillRect(mem_dc, ctypes.byref(rc), bg_brush)
        gdi32.DeleteObject(bg_brush)

        border_brush = gdi32.CreateSolidBrush(border_col)
        user32.FrameRect(mem_dc, ctypes.byref(rc), border_brush)
        gdi32.DeleteObject(border_brush)

        gdi32.SetBkMode(mem_dc, 1)
        gdi32.SetTextColor(mem_dc, text_col)
        old_font = gdi32.SelectObject(mem_dc, self.font)
        txt_rc = RECT(0, 10, w, 32)
        user32.DrawTextW(
            mem_dc, f"Громкость: {self.app.volume_percent}%", -1, ctypes.byref(txt_rc), 0x00000001
        )
        gdi32.SelectObject(mem_dc, old_font)

        pad = 22
        track_y = 48
        track_w = w - pad * 2
        fill_w = int(round(track_w * (self.app.volume_percent / 100.0)))

        null_pen = gdi32.GetStockObject(8)
        old_pen = gdi32.SelectObject(mem_dc, null_pen)

        tr_brush = gdi32.CreateSolidBrush(track_bg)
        old_br = gdi32.SelectObject(mem_dc, tr_brush)
        gdi32.RoundRect(mem_dc, pad, track_y - 2, pad + track_w, track_y + 2, 4, 4)
        gdi32.SelectObject(mem_dc, old_br)
        gdi32.DeleteObject(tr_brush)

        if fill_w > 0:
            ac_brush = gdi32.CreateSolidBrush(accent_col)
            old_br = gdi32.SelectObject(mem_dc, ac_brush)
            gdi32.RoundRect(mem_dc, pad, track_y - 2, pad + fill_w, track_y + 2, 4, 4)
            gdi32.SelectObject(mem_dc, old_br)
            gdi32.DeleteObject(ac_brush)

        knob_x = pad + fill_w
        knob_r = 7

        knob_brush = gdi32.CreateSolidBrush(accent_col)
        old_br = gdi32.SelectObject(mem_dc, knob_brush)
        gdi32.Ellipse(
            mem_dc, knob_x - knob_r, track_y - knob_r, knob_x + knob_r, track_y + knob_r
        )
        gdi32.SelectObject(mem_dc, old_br)
        gdi32.DeleteObject(knob_brush)

        gdi32.SelectObject(mem_dc, old_pen)

        gdi32.BitBlt(hdc, 0, 0, w, h, mem_dc, 0, 0, 0x00CC0020)
        gdi32.SelectObject(mem_dc, old_bmp)
        gdi32.DeleteObject(mem_bmp)
        gdi32.DeleteDC(mem_dc)

        user32.EndPaint(hwnd, ctypes.byref(ps))

    def wnd_proc(self, hwnd, msg, wparam, lparam):
        if msg == 0x000F:
            self._paint(hwnd)
            return 0
        elif msg == 0x0014:
            return 1
        elif msg == 0x0201:
            self.dragging = True
            user32.SetCapture(hwnd)
            mx = ctypes.c_short(lparam & 0xFFFF).value
            val = self._val_from_x(mx)
            self.app.apply_volume_live(val)
            user32.InvalidateRect(hwnd, None, False)
            return 0
        elif msg == 0x0200:
            if self.dragging:
                mx = ctypes.c_short(lparam & 0xFFFF).value
                val = self._val_from_x(mx)
                self.app.apply_volume_live(val)
                user32.InvalidateRect(hwnd, None, False)
            return 0
        elif msg == 0x0202:
            if self.dragging:
                self.dragging = False
                user32.ReleaseCapture()
            return 0
        elif msg == WM_ACTIVATE:
            if (wparam & 0xFFFF) == WA_INACTIVE:
                self.app.save_config()
                user32.DestroyWindow(hwnd)
                self.hwnd = None
            return 0
        elif msg == WM_DESTROY:
            self.hwnd = None
            return 0
        return user32.DefWindowProcW(hwnd, msg, wparam, lparam)

try:
    magnification = ctypes.WinDLL("Magnification", use_last_error=True)
except Exception:
    magnification = None

class MAGCOLOREFFECT(ctypes.Structure):
    _fields_ = [("transform", (ctypes.c_float * 5) * 5)]

class ScreenColorManager:
    def __init__(self):
        self.initialized = False
        self.current_effect = None
        self.is_default = True
        self.is_applied_now = False

        if magnification:
            try:
                magnification.MagInitialize.restype = wintypes.BOOL
                magnification.MagUninitialize.restype = wintypes.BOOL
                magnification.MagSetFullscreenColorEffect.argtypes = [
                    ctypes.POINTER(MAGCOLOREFFECT)
                ]
                magnification.MagSetFullscreenColorEffect.restype = wintypes.BOOL
                if magnification.MagInitialize():
                    self.initialized = True
            except Exception:
                pass

    def _mat_mul(self, a, b):
        res = [[0.0] * 5 for _ in range(5)]
        for i in range(5):
            for j in range(5):
                s = 0.0
                for k in range(5):
                    s += a[i][k] * b[k][j]
                res[i][j] = s
        return res

    def _build_identity(self):
        eff = MAGCOLOREFFECT()
        for i in range(5):
            eff.transform[i][i] = ctypes.c_float(1.0)
        return eff

    def apply(self, brightness=0, contrast=100, saturation=100, gamma=100, hue=0):
        if not self.initialized:
            return

        self.is_default = (
            brightness == 0
            and contrast == 100
            and saturation == 100
            and gamma == 100
            and hue == 0
        )

        m = [
            [1.0, 0.0, 0.0, 0.0, 0.0],
            [0.0, 1.0, 0.0, 0.0, 0.0],
            [0.0, 0.0, 1.0, 0.0, 0.0],
            [0.0, 0.0, 0.0, 1.0, 0.0],
            [0.0, 0.0, 0.0, 0.0, 1.0],
        ]

        if not self.is_default:
            s = saturation / 100.0
            rw, gw, bw = 0.2126, 0.7152, 0.0722
            sr = (1.0 - s) * rw
            sg = (1.0 - s) * gw
            sb = (1.0 - s) * bw
            sat_m = [
                [sr + s, sr,     sr,     0.0, 0.0],
                [sg,     sg + s, sg,     0.0, 0.0],
                [sb,     sb,     sb + s, 0.0, 0.0],
                [0.0,    0.0,    0.0,    1.0, 0.0],
                [0.0,    0.0,    0.0,    0.0, 1.0],
            ]
            m = self._mat_mul(m, sat_m)

            if hue != 0:
                rad = math.radians(hue)
                cos_v = math.cos(rad)
                sin_v = math.sin(rad)
                hue_m = [
                    [
                        rw + cos_v * (1.0 - rw) + sin_v * (-rw),
                        rw + cos_v * (-rw) + sin_v * 0.143,
                        rw + cos_v * (-rw) + sin_v * (-(1.0 - rw)),
                        0.0,
                        0.0,
                    ],
                    [
                        gw + cos_v * (-gw) + sin_v * (-gw),
                        gw + cos_v * (1.0 - gw) + sin_v * 0.140,
                        gw + cos_v * (-gw) + sin_v * gw,
                        0.0,
                        0.0,
                    ],
                    [
                        bw + cos_v * (-bw) + sin_v * (1.0 - bw),
                        bw + cos_v * (-bw) + sin_v * (-0.283),
                        bw + cos_v * (1.0 - bw) + sin_v * bw,
                        0.0,
                        0.0,
                    ],
                    [0.0, 0.0, 0.0, 1.0, 0.0],
                    [0.0, 0.0, 0.0, 0.0, 1.0],
                ]
                m = self._mat_mul(m, hue_m)

            c = contrast / 100.0
            g = gamma / 100.0
            scale = c * g
            b_off = (brightness / 100.0) + 0.5 * (1.0 - c) + 0.15 * (g - 1.0)

            bc_m = [
                [scale, 0.0,   0.0,   0.0, 0.0],
                [0.0,   scale, 0.0,   0.0, 0.0],
                [0.0,   0.0,   scale, 0.0, 0.0],
                [0.0,   0.0,   0.0,   1.0, 0.0],
                [b_off, b_off, b_off, 0.0, 1.0],
            ]
            m = self._mat_mul(m, bc_m)

        effect = MAGCOLOREFFECT()
        for r in range(5):
            for col in range(5):
                effect.transform[r][col] = ctypes.c_float(m[r][col])

        self.current_effect = effect
        if self.is_applied_now:
            magnification.MagSetFullscreenColorEffect(ctypes.byref(self.current_effect))

    def update(self, app):
        if not self.initialized:
            return

        should_apply = False
        if not self.is_default and not app.no_video:
            fg_hwnd = user32.GetForegroundWindow()
            if fg_hwnd:
                # Активно либо само окно scrcpy, либо окно настроек этого приложения
                if app.settings_popup.hwnd and fg_hwnd == app.settings_popup.hwnd:
                    should_apply = True
                elif app.process and app.process.poll() is None:
                    fg_pid = wintypes.DWORD()
                    user32.GetWindowThreadProcessId(fg_hwnd, ctypes.byref(fg_pid))
                    if fg_pid.value == app.process.pid:
                        should_apply = True

        if should_apply and not self.is_applied_now and self.current_effect:
            magnification.MagSetFullscreenColorEffect(ctypes.byref(self.current_effect))
            self.is_applied_now = True
        elif not should_apply and self.is_applied_now:
            ident = self._build_identity()
            magnification.MagSetFullscreenColorEffect(ctypes.byref(ident))
            self.is_applied_now = False

    def cleanup(self):
        if self.initialized:
            ident = self._build_identity()
            try:
                magnification.MagSetFullscreenColorEffect(ctypes.byref(ident))
                magnification.MagUninitialize()
            except Exception:
                pass
            self.initialized = False

class NativeSettingsPopup:
    def __init__(self, app):
        self.app = app
        self.hwnd = None
        self.registered = False
        self.active_slider = -1
        self.class_name = "ScrcpySettingsPopupWnd"
        self.wnd_proc_cb = WNDPROCTYPE(self.wnd_proc)
        self.font = gdi32.CreateFontW(
            -14, 0, 0, 0, 500, 0, 0, 0, 1, 0, 0, 5, 0, "Segoe UI"
        )
        self.title_font = gdi32.CreateFontW(
            -15, 0, 0, 0, 600, 0, 0, 0, 1, 0, 0, 5, 0, "Segoe UI"
        )
        self.width = 290
        self.row_h = 54
        self.top_pad = 44
        self.bottom_pad = 48
        self.height = self.top_pad + len(COLOR_SLIDERS) * self.row_h + self.bottom_pad

    def _register(self, hinst):
        if self.registered:
            return
        wc = WNDCLASS()
        wc.style = 0x0002 | 0x0001
        wc.lpfnWndProc = self.wnd_proc_cb
        wc.hInstance = hinst
        wc.hCursor = user32.LoadCursorW(None, 32512)
        wc.lpszClassName = self.class_name
        user32.RegisterClassW(ctypes.byref(wc))
        self.registered = True

    def show(self):
        if self.hwnd and user32.IsWindow(self.hwnd):
            user32.SetForegroundWindow(self.hwnd)
            return

        hinst = kernel32.GetModuleHandleW(None)
        self._register(hinst)
        self.active_slider = -1

        pt = POINT()
        user32.GetCursorPos(ctypes.byref(pt))
        x = max(10, min(pt.x - self.width // 2, MON_W - self.width - 10))
        y = max(10, min(pt.y - self.height - 18, MON_H - self.height - 45))

        self.hwnd = user32.CreateWindowExW(
            WS_EX_TOPMOST | WS_EX_TOOLWINDOW,
            self.class_name,
            "Настройки изображения",
            WS_POPUP | WS_VISIBLE,
            x,
            y,
            self.width,
            self.height,
            self.app.hwnd,
            None,
            hinst,
            None,
        )

        try:
            dwmapi = ctypes.WinDLL("dwmapi")
            pref = ctypes.c_int(2)
            dwmapi.DwmSetWindowAttribute(
                self.hwnd, 33, ctypes.byref(pref), ctypes.sizeof(pref)
            )
        except Exception:
            pass

        user32.SetForegroundWindow(self.hwnd)
        user32.InvalidateRect(self.hwnd, None, False)

    def _get_reset_btn_rect(self):
        btn_w = 110
        btn_h = 28
        bx = (self.width - btn_w) // 2
        by = self.height - 38
        return (bx, by, bx + btn_w, by + btn_h)

    def _slider_index_from_y(self, my):
        for idx in range(len(COLOR_SLIDERS)):
            row_top = self.top_pad + idx * self.row_h
            row_bot = row_top + self.row_h
            if row_top <= my <= row_bot:
                return idx
        return -1

    def _update_slider_from_x(self, idx, mx):
        if idx < 0 or idx >= len(COLOR_SLIDERS):
            return
        key, _, min_v, max_v, _, _ = COLOR_SLIDERS[idx]
        pad = 22
        track_w = self.width - pad * 2
        rel = max(0.0, min(1.0, (mx - pad) / float(track_w)))
        val = int(round(min_v + rel * (max_v - min_v)))
        self.app.color_settings[key] = val
        self.app.apply_color_settings()

    def _paint(self, hwnd):
        ps = PAINTSTRUCT()
        hdc = user32.BeginPaint(hwnd, ctypes.byref(ps))

        rc = RECT()
        user32.GetClientRect(hwnd, ctypes.byref(rc))
        w, h = rc.right, rc.bottom

        mem_dc = gdi32.CreateCompatibleDC(hdc)
        mem_bmp = gdi32.CreateCompatibleBitmap(hdc, w, h)
        old_bmp = gdi32.SelectObject(mem_dc, mem_bmp)

        bg_col = 0x00242424
        border_col = 0x003D3D3D
        text_col = 0x00FFFFFF
        subtext_col = 0x00BBBBBB
        track_bg = 0x00454545
        accent_col = 0x00D47800
        btn_bg = 0x00333333

        bg_brush = gdi32.CreateSolidBrush(bg_col)
        user32.FillRect(mem_dc, ctypes.byref(rc), bg_brush)
        gdi32.DeleteObject(bg_brush)

        border_brush = gdi32.CreateSolidBrush(border_col)
        user32.FrameRect(mem_dc, ctypes.byref(rc), border_brush)
        gdi32.DeleteObject(border_brush)

        gdi32.SetBkMode(mem_dc, 1)
        gdi32.SetTextColor(mem_dc, text_col)
        old_font = gdi32.SelectObject(mem_dc, self.title_font)
        title_rc = RECT(0, 12, w, 34)
        user32.DrawTextW(
            mem_dc, "Настройки изображения", -1, ctypes.byref(title_rc), 0x00000001
        )

        gdi32.SelectObject(mem_dc, self.font)
        pad = 22
        track_w = w - pad * 2
        null_pen = gdi32.GetStockObject(8)
        old_pen = gdi32.SelectObject(mem_dc, null_pen)

        for idx, (key, label, min_v, max_v, def_v, unit) in enumerate(COLOR_SLIDERS):
            val = self.app.color_settings.get(key, def_v)
            row_y = self.top_pad + idx * self.row_h

            gdi32.SetTextColor(mem_dc, subtext_col)
            lbl_rc = RECT(pad, row_y + 2, w - pad, row_y + 22)
            user32.DrawTextW(mem_dc, label, -1, ctypes.byref(lbl_rc), 0x00000000)

            gdi32.SetTextColor(mem_dc, text_col)
            prefix = "+" if (min_v < 0 and val > 0) else ""
            val_str = f"{prefix}{val}{unit}"
            val_rc = RECT(pad, row_y + 2, w - pad, row_y + 22)
            user32.DrawTextW(mem_dc, val_str, -1, ctypes.byref(val_rc), 0x00000002)

            track_y = row_y + 34
            ratio = (val - min_v) / float(max_v - min_v)
            fill_w = int(round(track_w * max(0.0, min(1.0, ratio))))

            tr_brush = gdi32.CreateSolidBrush(track_bg)
            old_br = gdi32.SelectObject(mem_dc, tr_brush)
            gdi32.RoundRect(mem_dc, pad, track_y - 2, pad + track_w, track_y + 2, 4, 4)
            gdi32.SelectObject(mem_dc, old_br)
            gdi32.DeleteObject(tr_brush)

            if fill_w > 0:
                ac_brush = gdi32.CreateSolidBrush(accent_col)
                old_br = gdi32.SelectObject(mem_dc, ac_brush)
                gdi32.RoundRect(mem_dc, pad, track_y - 2, pad + fill_w, track_y + 2, 4, 4)
                gdi32.SelectObject(mem_dc, old_br)
                gdi32.DeleteObject(ac_brush)

            knob_x = pad + fill_w
            knob_r = 6
            knob_brush = gdi32.CreateSolidBrush(accent_col)
            old_br = gdi32.SelectObject(mem_dc, knob_brush)
            gdi32.Ellipse(
                mem_dc, knob_x - knob_r, track_y - knob_r, knob_x + knob_r, track_y + knob_r
            )
            gdi32.SelectObject(mem_dc, old_br)
            gdi32.DeleteObject(knob_brush)

        bx1, by1, bx2, by2 = self._get_reset_btn_rect()
        btn_brush = gdi32.CreateSolidBrush(btn_bg)
        old_br = gdi32.SelectObject(mem_dc, btn_brush)
        gdi32.RoundRect(mem_dc, bx1, by1, bx2, by2, 6, 6)
        gdi32.SelectObject(mem_dc, old_br)
        gdi32.DeleteObject(btn_brush)

        gdi32.SetTextColor(mem_dc, text_col)
        btn_rc = RECT(bx1, by1, bx2, by2)
        user32.DrawTextW(
            mem_dc, "Сбросить", -1, ctypes.byref(btn_rc), 0x00000001 | 0x00000004 | 0x00000020
        )

        gdi32.SelectObject(mem_dc, old_pen)
        gdi32.SelectObject(mem_dc, old_font)

        gdi32.BitBlt(hdc, 0, 0, w, h, mem_dc, 0, 0, 0x00CC0020)
        gdi32.SelectObject(mem_dc, old_bmp)
        gdi32.DeleteObject(mem_bmp)
        gdi32.DeleteDC(mem_dc)

        user32.EndPaint(hwnd, ctypes.byref(ps))

    def wnd_proc(self, hwnd, msg, wparam, lparam):
        if msg == 0x000F:
            self._paint(hwnd)
            return 0
        elif msg == 0x0014:
            return 1
        elif msg == 0x0201:
            mx = ctypes.c_short(lparam & 0xFFFF).value
            my = ctypes.c_short((lparam >> 16) & 0xFFFF).value

            bx1, by1, bx2, by2 = self._get_reset_btn_rect()
            if bx1 <= mx <= bx2 and by1 <= my <= by2:
                self.app.reset_color_settings()
                user32.InvalidateRect(hwnd, None, False)
                return 0

            idx = self._slider_index_from_y(my)
            if idx != -1:
                self.active_slider = idx
                user32.SetCapture(hwnd)
                self._update_slider_from_x(idx, mx)
                user32.InvalidateRect(hwnd, None, False)
            return 0
        elif msg == 0x0200:
            if self.active_slider != -1:
                mx = ctypes.c_short(lparam & 0xFFFF).value
                self._update_slider_from_x(self.active_slider, mx)
                user32.InvalidateRect(hwnd, None, False)
            return 0
        elif msg == 0x0202:
            if self.active_slider != -1:
                self.active_slider = -1
                user32.ReleaseCapture()
            return 0
        elif msg == WM_ACTIVATE:
            if (wparam & 0xFFFF) == WA_INACTIVE:
                self.app.save_config()
                user32.DestroyWindow(hwnd)
                self.hwnd = None
            return 0
        elif msg == WM_DESTROY:
            self.hwnd = None
            return 0
        return user32.DefWindowProcW(hwnd, msg, wparam, lparam)

WH_KEYBOARD_LL = 13
WM_KEYDOWN = 0x0100
WM_SYSKEYDOWN = 0x0104

class KBDLLHOOKSTRUCT(ctypes.Structure):
    _fields_ = [
        ("vkCode", wintypes.DWORD),
        ("scanCode", wintypes.DWORD),
        ("flags", wintypes.DWORD),
        ("time", wintypes.DWORD),
        ("dwExtraInfo", ctypes.c_size_t),
    ]

HOOKPROC = ctypes.WINFUNCTYPE(LRESULT, ctypes.c_int, WPARAM, LPARAM)
user32.SetWindowsHookExW.argtypes = [ctypes.c_int, HOOKPROC, wintypes.HINSTANCE, wintypes.DWORD]
user32.SetWindowsHookExW.restype = wintypes.HHOOK
user32.CallNextHookEx.argtypes = [wintypes.HHOOK, ctypes.c_int, WPARAM, LPARAM]
user32.CallNextHookEx.restype = LRESULT
user32.GetKeyboardLayout.argtypes = [wintypes.DWORD]
user32.GetKeyboardLayout.restype = wintypes.HKL
user32.ToUnicodeEx.argtypes = [
    wintypes.UINT, wintypes.UINT, ctypes.POINTER(ctypes.c_ubyte),
    wintypes.LPWSTR, ctypes.c_int, wintypes.UINT, wintypes.HKL
]
user32.ToUnicodeEx.restype = ctypes.c_int

kernel32.GlobalAlloc.argtypes = [wintypes.UINT, ctypes.c_size_t]
kernel32.GlobalAlloc.restype = wintypes.HGLOBAL
kernel32.GlobalLock.argtypes = [wintypes.HGLOBAL]
kernel32.GlobalLock.restype = ctypes.c_void_p
kernel32.GlobalUnlock.argtypes = [wintypes.HGLOBAL]
kernel32.GlobalUnlock.restype = wintypes.BOOL
user32.GetClipboardData.argtypes = [wintypes.UINT]
user32.GetClipboardData.restype = wintypes.HANDLE
user32.SetClipboardData.argtypes = [wintypes.UINT, wintypes.HANDLE]
user32.SetClipboardData.restype = wintypes.HANDLE

class KeyboardLayoutHelper:
    def __init__(self, app):
        self.app = app
        self.hook = None
        self.hook_proc = HOOKPROC(self._low_level_proc)
        self._lock = threading.Lock()
        self._text_buffer = []
        self._flush_timer = None
        self._delay = 1.0

    def start(self):
        threading.Thread(target=self._hook_thread, daemon=True).start()

    def _hook_thread(self):
        self.hook = user32.SetWindowsHookExW(WH_KEYBOARD_LL, self.hook_proc, None, 0)
        msg = wintypes.MSG()
        while user32.GetMessageW(ctypes.byref(msg), None, 0, 0) > 0:
            user32.TranslateMessage(ctypes.byref(msg))
            user32.DispatchMessageW(ctypes.byref(msg))

    def _is_scrcpy_active(self):
        if not self.app.process or self.app.process.poll() is not None:
            return False
        fg_hwnd = user32.GetForegroundWindow()
        if not fg_hwnd:
            return False
        fg_pid = wintypes.DWORD()
        user32.GetWindowThreadProcessId(fg_hwnd, ctypes.byref(fg_pid))
        return fg_pid.value == self.app.process.pid

    def _get_unicode_char(self, vk_code, scan_code):
        fg_hwnd = user32.GetForegroundWindow()
        thread_id = user32.GetWindowThreadProcessId(fg_hwnd, None)
        hkl = user32.GetKeyboardLayout(thread_id)

        state = (ctypes.c_ubyte * 256)()
        for vk in (0x10, 0x11, 0x12, 0xA0, 0xA1, 0xA2, 0xA3, 0xA4, 0xA5):
            if user32.GetAsyncKeyState(vk) & 0x8000:
                state[vk] = 0x80
        if user32.GetKeyState(0x14) & 0x0001:
            state[0x14] = 0x01

        buf = ctypes.create_unicode_buffer(8)
        res = user32.ToUnicodeEx(vk_code, scan_code, state, buf, len(buf), 0, hkl)
        if res == 1:
            return buf.value
        return None

    def _write_clipboard_text(self, text):
        CF_UNICODETEXT = 13
        GMEM_MOVEABLE = 0x0002
        data = (text + "\x00").encode("utf-16le")
        h_mem = kernel32.GlobalAlloc(GMEM_MOVEABLE, len(data))
        if h_mem:
            ptr = kernel32.GlobalLock(h_mem)
            if ptr:
                ctypes.memmove(ptr, data, len(data))
                kernel32.GlobalUnlock(h_mem)
                if user32.OpenClipboard(None):
                    user32.EmptyClipboard()
                    user32.SetClipboardData(CF_UNICODETEXT, h_mem)
                    user32.CloseClipboard()

    def _clear_clipboard(self):
        if user32.OpenClipboard(None):
            user32.EmptyClipboard()
            user32.CloseClipboard()

    def _flush_buffer(self):
        with self._lock:
            if not self._text_buffer:
                return
            full_text = "".join(self._text_buffer)
            self._text_buffer.clear()

        self._write_clipboard_text(full_text)
        time.sleep(0.04)

        shift_held = bool(user32.GetAsyncKeyState(0x10) & 0x8000)
        if shift_held:
            user32.keybd_event(0x10, 0x2A, 0x0002, 0)

        # Отправка всего накопленного текста разом (Left Alt + V)
        user32.keybd_event(0xA4, 0x38, 0, 0)
        user32.keybd_event(0x56, 0x2F, 0, 0)
        time.sleep(0.015)
        user32.keybd_event(0x56, 0x2F, 0x0002, 0)
        user32.keybd_event(0xA4, 0x38, 0x0002, 0)

        if shift_held:
            user32.keybd_event(0x10, 0x2A, 0, 0)

        # Небольшая пауза, чтобы scrcpy успел прочитать текст, после чего чистим буфер
        time.sleep(0.15)
        self._clear_clipboard()

    def _queue_char(self, ch):
        with self._lock:
            self._text_buffer.append(ch)
            if self._flush_timer:
                self._flush_timer.cancel()
            self._flush_timer = threading.Timer(self._delay, self._flush_buffer)
            self._flush_timer.daemon = True
            self._flush_timer.start()

    def _low_level_proc(self, nCode, wParam, lParam):
        if nCode >= 0 and wParam in (WM_KEYDOWN, WM_SYSKEYDOWN):
            kb = ctypes.cast(lParam, ctypes.POINTER(KBDLLHOOKSTRUCT)).contents
            if (
                not (kb.flags & 0x10)
                and not (user32.GetAsyncKeyState(0x11) & 0x8000)
                and not (user32.GetAsyncKeyState(0x12) & 0x8000)
            ):
                if self._is_scrcpy_active():
                    # Удаление последнего символа из памяти при нажатии Backspace
                    if kb.vkCode == 0x08:
                        with self._lock:
                            if self._text_buffer:
                                self._text_buffer.pop()
                                if self._flush_timer:
                                    self._flush_timer.cancel()
                                if self._text_buffer:
                                    self._flush_timer = threading.Timer(self._delay, self._flush_buffer)
                                    self._flush_timer.daemon = True
                                    self._flush_timer.start()
                                return 1

                    # Мгновенная отправка при нажатии Enter
                    if kb.vkCode == 0x0D:
                        with self._lock:
                            has_text = bool(self._text_buffer)
                            if self._flush_timer:
                                self._flush_timer.cancel()
                        if has_text:
                            threading.Thread(target=self._flush_buffer, daemon=True).start()

                    ch = self._get_unicode_char(kb.vkCode, kb.scanCode)
                    if ch:
                        is_non_ascii = ord(ch[0]) > 127
                        with self._lock:
                            has_buffer = bool(self._text_buffer)

                        if is_non_ascii or (has_buffer and ch.isprintable()):
                            self._queue_char(ch)
                            return 1

        return user32.CallNextHookEx(self.hook, nCode, wParam, lParam)

class ScrcpyTrayApp:
    def __init__(self):
        self.process = None
        self.console_visible = False
        self.user_console_visible = False
        self.auto_console_shown = False
        self.is_restarting = False
        self.needs_restart_on_show = False
        self.console_hwnd = kernel32.GetConsoleWindow()
        self.hwnd = None
        self.nid = None

        self.kb_helper = KeyboardLayoutHelper(self)
        self.kb_helper.start()

        self.saved_rect = None
        self.was_fullscreen = False
        self.was_maximized = False
        self.cached_device_info = None
        self.swap_lock = threading.Lock()

        self.res_index = 0
        self.vsync_enabled = False
        self.no_video = False
        self.volume_percent = 100
        self.vol_popup = NativeVolumePopup(self)

        self.color_settings = {
            "brightness": 0,
            "contrast": 100,
            "saturation": 100,
            "gamma": 100,
            "hue": 0,
        }
        self.color_mgr = ScreenColorManager()
        self.settings_popup = NativeSettingsPopup(self)

        self.load_or_create_config()
        self.apply_color_settings()

        if self.console_hwnd:
            sys_menu = user32.GetSystemMenu(self.console_hwnd, False)
            if sys_menu:
                user32.DeleteMenu(sys_menu, SC_CLOSE, MF_BYCOMMAND)
            if self.user_console_visible:
                self.show_console(by_user=True)
            else:
                self.hide_console(by_user=False)

    def apply_color_settings(self):
        self.color_mgr.apply(
            brightness=self.color_settings.get("brightness", 0),
            contrast=self.color_settings.get("contrast", 100),
            saturation=self.color_settings.get("saturation", 100),
            gamma=self.color_settings.get("gamma", 100),
            hue=self.color_settings.get("hue", 0),
        )

    def reset_color_settings(self):
        for key, _, _, _, def_v, _ in COLOR_SLIDERS:
            self.color_settings[key] = def_v
        self.apply_color_settings()
        self.save_config()

    def _clamp_rect_to_screen(self, rect_tuple):
        if not rect_tuple:
            return None
        x, y, w, h = rect_tuple
        w = max(160, min(w, MON_W))
        h = max(160, min(h, MON_H))
        x = max(0, min(x, MON_W - min(w, 100)))
        y = max(0, min(y, MON_H - min(h, 100)))
        return (x, y, w, h)

    def load_or_create_config(self):
        if not os.path.exists(SCRCPY_PATH):
            return
        if os.path.exists(CONFIG_PATH):
            try:
                with open(CONFIG_PATH, "r", encoding="utf-8") as f:
                    data = json.load(f)
                    saved_key = data.get("resolution", "auto")
                    for idx, (key, _, _) in enumerate(ASPECT_RATIOS):
                        if key == saved_key:
                            self.res_index = idx
                            break
                    self.vsync_enabled = bool(data.get("vsync", False))
                    self.no_video = bool(data.get("no_video", False))
                    self.user_console_visible = bool(data.get("console_visible", False))
                    vol = int(data.get("volume", 100))
                    self.volume_percent = max(0, min(100, vol))
                    rect = data.get("window_rect")
                    saved_colors = data.get("color_settings")
                    if isinstance(saved_colors, dict):
                        for key, _, min_v, max_v, def_v, _ in COLOR_SLIDERS:
                            val = int(saved_colors.get(key, def_v))
                            self.color_settings[key] = max(min_v, min(max_v, val))

                    if isinstance(rect, list) and len(rect) == 4:
                        x, y, w, h = [int(v) for v in rect]
                        if w > 100 and h > 100:
                            self.saved_rect = self._clamp_rect_to_screen((x, y, w, h))
            except Exception as e:
                print(f"[WARN] Ошибка чтения {CONFIG_PATH}: {e}")
                self.save_config()
        else:
            self.save_config()

    def save_config(self):
        if not os.path.exists(SCRCPY_PATH):
            return
        self.capture_window_rect()
        try:
            key, _, _ = ASPECT_RATIOS[self.res_index]
            payload = {
                "resolution": key,
                "vsync": self.vsync_enabled,
                "color_settings": self.color_settings,
                "no_video": self.no_video,
                "console_visible": self.user_console_visible,
                "volume": self.volume_percent,
                "window_rect": list(self.saved_rect) if self.saved_rect else None,
            }
            with open(CONFIG_PATH, "w", encoding="utf-8") as f:
                json.dump(payload, f, indent=4, ensure_ascii=False)
        except Exception as e:
            print(f"[WARN] Ошибка сохранения {CONFIG_PATH}: {e}")

    def _is_window_fullscreen(self, hwnd):
        if not hwnd:
            return False
        rect = RECT()
        if not user32.GetWindowRect(hwnd, ctypes.byref(rect)):
            return False
        win_w = rect.right - rect.left
        win_h = rect.bottom - rect.top
        # Проверяем, совпадает ли окно с размером монитора (с небольшим допуском)
        return (
            rect.left <= 1
            and rect.top <= 1
            and win_w >= MON_W - 1
            and win_h >= MON_H - 1
        )

    def capture_window_rect(self):
        if self.no_video:
            return
        if self.process and self.process.poll() is None:
            hwnd = self.find_scrcpy_window(self.process.pid, include_hidden=False)
            if hwnd and not user32.IsZoomed(hwnd) and not self._is_window_fullscreen(hwnd):
                rect = RECT()
                if user32.GetWindowRect(hwnd, ctypes.byref(rect)):
                    win_w = rect.right - rect.left
                    win_h = rect.bottom - rect.top
                    if win_w > 100 and win_h > 100:
                        clamped = self._clamp_rect_to_screen((rect.left, rect.top, win_w, win_h))
                        self.saved_rect = clamped
                        if clamped[:2] != (rect.left, rect.top):
                            user32.SetWindowPos(
                                hwnd, 0, clamped[0], clamped[1], 0, 0,
                                SWP_NOSIZE | SWP_NOZORDER | SWP_NOACTIVATE
                            )

    def apply_volume_live(self, val):
        self.volume_percent = max(0, min(100, int(val)))
        pid = self.process.pid if (self.process and self.process.poll() is None) else None
        if pid:
            threading.Thread(
                target=set_process_audio_volume, args=(pid, self.volume_percent), daemon=True
            ).start()

    def find_scrcpy_window(self, pid, include_hidden=True):
        found_hwnd = None
        EnumWindowsProc = ctypes.WINFUNCTYPE(
            wintypes.BOOL, wintypes.HWND, wintypes.LPARAM
        )

        def callback(hwnd, lparam):
            nonlocal found_hwnd
            if include_hidden or user32.IsWindowVisible(hwnd):
                proc_id = wintypes.DWORD()
                user32.GetWindowThreadProcessId(hwnd, ctypes.byref(proc_id))
                if proc_id.value == pid:
                    title_len = user32.GetWindowTextLengthW(hwnd)
                    if title_len > 0:
                        found_hwnd = hwnd
                        return False
            return True

        user32.EnumWindows(EnumWindowsProc(callback), 0)
        return found_hwnd

    def ensure_adb_ready(self):
        if not os.path.exists(ADB_PATH):
            return False

        try:
            subprocess.run(
                [ADB_PATH, "start-server"],
                creationflags=subprocess.CREATE_NO_WINDOW,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                stdin=subprocess.DEVNULL,
                timeout=10,
            )
        except Exception:
            pass

        for _ in range(15):
            try:
                out = subprocess.check_output(
                    [ADB_PATH, "devices"],
                    creationflags=subprocess.CREATE_NO_WINDOW,
                    stderr=subprocess.DEVNULL,
                    stdin=subprocess.DEVNULL,
                    text=True,
                    timeout=3,
                )
                for line in out.splitlines()[1:]:
                    if "\tdevice" in line:
                        return True
            except Exception:
                pass
            time.sleep(0.5)
        return False

    def get_device_info(self, force_refresh=False):
        if self.cached_device_info and not force_refresh:
            return self.cached_device_info
        if not os.path.exists(ADB_PATH):
            return None
        try:
            out_size = subprocess.check_output(
                [ADB_PATH, "shell", "wm", "size"],
                creationflags=subprocess.CREATE_NO_WINDOW,
                stderr=subprocess.DEVNULL,
                stdin=subprocess.DEVNULL,
                text=True,
                timeout=3,
            )
            w, h = 0, 0
            for line in out_size.splitlines():
                if "Override size:" in line:
                    m = re.search(r"(\d+)x(\d+)", line)
                    if m:
                        w, h = int(m.group(1)), int(m.group(2))
                        break
            if w == 0:
                for line in out_size.splitlines():
                    if "Physical size:" in line:
                        m = re.search(r"(\d+)x(\d+)", line)
                        if m:
                            w, h = int(m.group(1)), int(m.group(2))
                            break
            if w > 0 and h > 0:
                self.cached_device_info = (min(w, h), max(w, h))
                return self.cached_device_info
        except Exception:
            pass
        return self.cached_device_info

    def build_scrcpy_args(self, fullscreen=False, keep_exact_size=False):
        args = [SCRCPY_PATH]

        if fullscreen:
            args.append("--fullscreen")

        if self.vsync_enabled:
            args.append("--render-driver=direct3d")

        if self.saved_rect and not fullscreen and not self.was_maximized:
            x, y, w, h = self.saved_rect
            if w > 100 and h > 100:
                args.extend([f"--window-x={x}", f"--window-y={y}"])
                if keep_exact_size:
                    args.extend([f"--window-width={w}", f"--window-height={h}"])
                elif w >= h:
                    args.append(f"--window-width={w}")
                else:
                    args.append(f"--window-height={h}")

        _, _, ratio_val = ASPECT_RATIOS[self.res_index]
        if ratio_val > 0.0:
            info = self.get_device_info()
            if info:
                base_w, base_h = info
                long_to_short = ratio_val if ratio_val >= 1.0 else (1.0 / ratio_val)
                dev_long_to_short = base_h / base_w

                if dev_long_to_short > long_to_short:
                    crop_w = (base_w // 16) * 16
                    crop_h = (int(round(crop_w * long_to_short)) // 16) * 16
                    if crop_h > base_h:
                        crop_h = (base_h // 16) * 16
                    off_x = ((base_w - crop_w) // 2) & ~1
                    off_y = ((base_h - crop_h) // 2) & ~1
                else:
                    crop_h = (base_h // 16) * 16
                    crop_w = (int(round(crop_h / long_to_short)) // 16) * 16
                    if crop_w > base_w:
                        crop_w = (base_w // 16) * 16
                    off_x = ((base_w - crop_w) // 2) & ~1
                    off_y = ((base_h - crop_h) // 2) & ~1

                args.append(f"--crop={crop_w}:{crop_h}:{off_x}:{off_y}")

        return args

    def _pipe_reader(self, pipe):
        try:
            for line in iter(pipe.readline, ""):
                if line:
                    print(line.rstrip(), flush=True)
        except Exception:
            pass
        finally:
            try:
                pipe.close()
            except Exception:
                pass

    def _spawn_scrcpy(self, cmd):
        proc = subprocess.Popen(
            cmd,
            creationflags=subprocess.CREATE_NO_WINDOW,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            stdin=subprocess.DEVNULL,
            text=True,
            encoding="utf-8",
            errors="replace",
            bufsize=1,
        )
        threading.Thread(
            target=self._pipe_reader, args=(proc.stdout,), daemon=True
        ).start()
        return proc

    def _watch_window_and_audio(self, proc):
        for _ in range(30):
            if proc.poll() is not None:
                return
            if self.no_video:
                hwnd = self.find_scrcpy_window(proc.pid, include_hidden=True)
                if hwnd and user32.IsWindowVisible(hwnd):
                    user32.ShowWindow(hwnd, SW_HIDE)
            set_process_audio_volume(proc.pid, self.volume_percent)
            time.sleep(0.2)

        last_saved = self.saved_rect
        while proc.poll() is None and self.process == proc:
            if not self.no_video:
                self.capture_window_rect()
                if self.saved_rect and self.saved_rect != last_saved:
                    last_saved = self.saved_rect
                    self.save_config()
            time.sleep(1.0)

    def toggle_video_visibility(self):
        self.no_video = not self.no_video
        self.save_config()

        if not self.process or self.process.poll() is not None:
            return

        hwnd = self.find_scrcpy_window(self.process.pid, include_hidden=True)
        if not hwnd:
            self.restart_scrcpy()
            return

        if self.no_video:
            self.was_fullscreen = self._is_window_fullscreen(hwnd)
            self.was_maximized = bool(user32.IsZoomed(hwnd)) if not self.was_fullscreen else False
            if not self.was_fullscreen and not self.was_maximized:
                rect = RECT()
                if user32.GetWindowRect(hwnd, ctypes.byref(rect)):
                    win_w = rect.right - rect.left
                    win_h = rect.bottom - rect.top
                    if win_w > 100 and win_h > 100:
                        self.saved_rect = self._clamp_rect_to_screen((rect.left, rect.top, win_w, win_h))
                        self.save_config()
            user32.ShowWindow(hwnd, SW_HIDE)
        else:
            if self.needs_restart_on_show:
                self.needs_restart_on_show = False
                self.restart_scrcpy()
                return
            user32.ShowWindow(hwnd, SW_SHOW)
            if self.was_maximized and not self.was_fullscreen:
                user32.ShowWindow(hwnd, SW_MAXIMIZE)
            user32.SetForegroundWindow(hwnd)

    def start_scrcpy(self):
        if not os.path.exists(SCRCPY_PATH):
            print(f"[ОШИБКА] Файл {SCRCPY_PATH} не найден!", flush=True)
            if self.console_hwnd:
                user32.GetSystemMenu(self.console_hwnd, True)
            self.show_console(by_user=False)
            return

        if not self.ensure_adb_ready():
            if not self.user_console_visible:
                self.auto_console_shown = True
                self.show_console(by_user=False)

        for attempt in range(3):
            cmd = self.build_scrcpy_args(keep_exact_size=True)
            print(f"[INFO] Запуск (попытка {attempt + 1}): {' '.join(cmd)}")

            start_t = time.time()
            proc = self._spawn_scrcpy(cmd)
            self.process = proc

            threading.Thread(
                target=self._watch_window_and_audio, args=(proc,), daemon=True
            ).start()

            def _check_connected(p):
                time.sleep(2.5)
                if p.poll() is None and self.process == p and not self.is_restarting:
                    if self.auto_console_shown and not self.user_console_visible:
                        self.auto_console_shown = False
                        self.hide_console(by_user=False)

            threading.Thread(target=_check_connected, args=(proc,), daemon=True).start()

            proc.wait()
            elapsed = time.time() - start_t

            if self.process != proc or self.is_restarting:
                return

            if elapsed < 2.5 and attempt < 2:
                if not self.user_console_visible:
                    self.auto_console_shown = True
                    self.show_console(by_user=False)
                time.sleep(1.5)
                self.ensure_adb_ready()
                continue

            break

        if self.process == proc and not self.is_restarting:
            self.exit_app()

    def restart_scrcpy(self):
        if self.no_video:
            self.needs_restart_on_show = True
            self.save_config()
            return

        if not self.swap_lock.acquire(blocking=False):
            return

        self.was_fullscreen = False
        self.was_maximized = False

        if self.process and self.process.poll() is None:
            hwnd = self.find_scrcpy_window(self.process.pid, include_hidden=True)
            if hwnd:
                if self._is_window_fullscreen(hwnd):
                    self.was_fullscreen = True
                elif user32.IsZoomed(hwnd):
                    self.was_maximized = True
                else:
                    rect = RECT()
                    if user32.GetWindowRect(hwnd, ctypes.byref(rect)):
                        win_w = rect.right - rect.left
                        win_h = rect.bottom - rect.top
                        if win_w > 100 and win_h > 100:
                            self.saved_rect = self._clamp_rect_to_screen((rect.left, rect.top, win_w, win_h))

        self.save_config()
        self.is_restarting = True
        threading.Thread(target=self._hot_swap, daemon=True).start()

    def _hot_swap(self):
        try:
            cmd = self.build_scrcpy_args(fullscreen=self.was_fullscreen, keep_exact_size=False)
            print(f"[INFO] Бесшовное применение: {' '.join(cmd)}")

            old_proc = self.process
            old_hwnd = self.find_scrcpy_window(old_proc.pid, include_hidden=True) if (old_proc and old_proc.poll() is None) else None

            new_proc = self._spawn_scrcpy(cmd)
            self.process = new_proc

            new_hwnd = None
            for _ in range(120):
                if new_proc.poll() is not None:
                    break
                new_hwnd = self.find_scrcpy_window(new_proc.pid, include_hidden=True)
                if new_hwnd:
                    rc = RECT()
                    user32.GetClientRect(new_hwnd, ctypes.byref(rc))
                    if (rc.right - rc.left) > 50 and (rc.bottom - rc.top) > 50:
                        break
                time.sleep(0.025)

            if new_hwnd and new_proc.poll() is None:
                if self.no_video:
                    user32.ShowWindow(new_hwnd, SW_HIDE)
                elif self.was_fullscreen:
                    user32.SetWindowPos(new_hwnd, HWND_TOPMOST, 0, 0, 0, 0, SWP_NOMOVE | SWP_NOSIZE | SWP_SHOWWINDOW)
                    user32.SetForegroundWindow(new_hwnd)
                elif self.was_maximized:
                    user32.ShowWindow(new_hwnd, SW_MAXIMIZE)
                    user32.SetForegroundWindow(new_hwnd)
                elif self.saved_rect:
                    x, y, _, _ = self.saved_rect
                    user32.SetWindowPos(
                        new_hwnd, HWND_TOPMOST, x, y, 0, 0, SWP_NOSIZE | SWP_SHOWWINDOW
                    )
                    user32.SetForegroundWindow(new_hwnd)

                for _ in range(8):
                    set_process_audio_volume(new_proc.pid, self.volume_percent)
                    time.sleep(0.03)

                if old_proc and old_proc.poll() is None:
                    set_process_audio_volume(old_proc.pid, 0)
                    set_process_audio_volume(new_proc.pid, self.volume_percent)

                if not self.no_video and not self.was_fullscreen:
                    user32.SetWindowPos(
                        new_hwnd, HWND_NOTOPMOST, 0, 0, 0, 0, SWP_NOMOVE | SWP_NOSIZE | SWP_NOACTIVATE
                    )

                if old_hwnd:
                    user32.ShowWindow(old_hwnd, SW_HIDE)
                if old_proc and old_proc.poll() is None:
                    old_proc.terminate()
            else:
                if old_proc and old_proc.poll() is None:
                    old_proc.terminate()

            self.is_restarting = False

            threading.Thread(
                target=self._watch_window_and_audio, args=(new_proc,), daemon=True
            ).start()

            if not self.user_console_visible and not self.auto_console_shown:
                self.hide_console(by_user=False)
        finally:
            self.is_restarting = False
            if self.swap_lock.locked():
                self.swap_lock.release()

        new_proc.wait()
        if self.process == new_proc and not self.is_restarting:
            self.exit_app()

    def toggle_console(self):
        if self.console_visible:
            self.hide_console(by_user=True)
        else:
            self.show_console(by_user=True)

    def show_console(self, by_user=False):
        if by_user:
            self.user_console_visible = True
            self.auto_console_shown = False
            self.save_config()
        if self.console_hwnd:
            user32.ShowWindow(self.console_hwnd, SW_SHOW)
            user32.SetForegroundWindow(self.console_hwnd)
            self.console_visible = True

    def hide_console(self, by_user=False):
        if by_user:
            self.user_console_visible = False
            self.auto_console_shown = False
            self.save_config()
        if self.console_hwnd:
            user32.ShowWindow(self.console_hwnd, SW_HIDE)
            self.console_visible = False

    def exit_app(self):
        try:
            self.save_config()
            self.color_mgr.cleanup()
            if self.nid:
                shell32.Shell_NotifyIconW(NIM_DELETE, ctypes.byref(self.nid))
            if self.process and self.process.poll() is None:
                subprocess.run(
                    ["taskkill", "/F", "/T", "/PID", str(self.process.pid)],
                    creationflags=subprocess.CREATE_NO_WINDOW,
                )
        finally:
            os._exit(0)

    def _apply_menu_bg(self, hmenu, bg_brush):
        class MENUINFO(ctypes.Structure):
            _fields_ = [
                ("cbSize", wintypes.DWORD),
                ("fMask", wintypes.DWORD),
                ("dwStyle", wintypes.DWORD),
                ("cyMax", wintypes.UINT),
                ("hbrBack", wintypes.HBRUSH),
                ("dwContextHelpID", wintypes.DWORD),
                ("dwMenuData", ctypes.c_size_t),
            ]
        mi = MENUINFO()
        mi.cbSize = ctypes.sizeof(MENUINFO)
        mi.fMask = 0x00000002 | 0x80000000
        mi.hbrBack = bg_brush
        user32.SetMenuInfo(hmenu, ctypes.byref(mi))

    def show_context_menu(self):
        menu = user32.CreatePopupMenu()

        no_video_flags = MF_STRING | (MF_CHECKED if self.no_video else MF_UNCHECKED)
        user32.AppendMenuW(menu, no_video_flags, ID_TOGGLE_NO_VIDEO, "Только звук (скрыть видео)")
        user32.AppendMenuW(menu, MF_SEPARATOR, 0, None)

        res_menu = user32.CreatePopupMenu()
        for idx, (_, label, _) in enumerate(ASPECT_RATIOS):
            flags = MF_STRING | (MF_CHECKED if idx == self.res_index else MF_UNCHECKED)
            user32.AppendMenuW(res_menu, flags, ID_RES_BASE + idx, label)

        user32.AppendMenuW(menu, MF_POPUP, res_menu, "Разрешение")

        vsync_flags = MF_STRING | (MF_CHECKED if self.vsync_enabled else MF_UNCHECKED)
        user32.AppendMenuW(menu, vsync_flags, ID_TOGGLE_VSYNC, "V-Sync")

        user32.AppendMenuW(menu, MF_STRING, ID_SETTINGS, "Настройки")

        user32.AppendMenuW(menu, MF_SEPARATOR, 0, None)

        console_label = "Скрыть консоль" if self.console_visible else "Показать консоль"
        user32.AppendMenuW(menu, MF_STRING, ID_TOGGLE_CONSOLE, console_label)
        user32.AppendMenuW(menu, MF_SEPARATOR, 0, None)
        user32.AppendMenuW(menu, MF_STRING, ID_EXIT, "Выход")

        pt = POINT()
        user32.GetCursorPos(ctypes.byref(pt))
        user32.SetForegroundWindow(self.hwnd)
        user32.TrackPopupMenu(
            menu,
            TPM_LEFTALIGN | TPM_BOTTOMALIGN | TPM_RIGHTBUTTON,
            pt.x,
            pt.y,
            0,
            self.hwnd,
            None,
        )
        user32.DestroyMenu(menu)

    def wnd_proc(self, hwnd, msg, wparam, lparam):
        if msg == WM_TRAYICON:
            event = lparam & 0xFFFF
            if event == WM_LBUTTONUP:
                self.vol_popup.toggle()
            elif event == WM_RBUTTONUP:
                self.show_context_menu()
            elif event == WM_LBUTTONDBLCLK:
                self.toggle_console()
            return 0
        elif msg == 0x0113:
            self.color_mgr.update(self)
            return 0
        elif msg == WM_COMMAND:
            cmd_id = wparam & 0xFFFF
            if cmd_id == ID_TOGGLE_NO_VIDEO:
                self.toggle_video_visibility()
            elif cmd_id == ID_TOGGLE_CONSOLE:
                self.toggle_console()
            elif cmd_id == ID_TOGGLE_VSYNC:
                self.vsync_enabled = not self.vsync_enabled
                self.restart_scrcpy()
            elif cmd_id == ID_SETTINGS:
                self.settings_popup.show()
            elif cmd_id == ID_EXIT:
                self.exit_app()
            elif ID_RES_BASE <= cmd_id < ID_RES_BASE + len(ASPECT_RATIOS):
                self.res_index = cmd_id - ID_RES_BASE
                self.restart_scrcpy()
            return 0
        elif msg == WM_DESTROY:
            self.exit_app()
            return 0
        return user32.DefWindowProcW(hwnd, msg, wparam, lparam)

    def run(self):
        if not os.path.exists(SCRCPY_PATH):
            print(f"[ОШИБКА] Файл {SCRCPY_PATH} не найден!", flush=True)
            if self.console_hwnd:
                user32.GetSystemMenu(self.console_hwnd, True)
            self.show_console()
            msg = wintypes.MSG()
            while user32.GetMessageW(ctypes.byref(msg), None, 0, 0) > 0:
                user32.TranslateMessage(ctypes.byref(msg))
                user32.DispatchMessageW(ctypes.byref(msg))
            return

        try:
            uxtheme = ctypes.WinDLL("uxtheme")
            set_preferred_app_mode = ctypes.WINFUNCTYPE(ctypes.c_int, ctypes.c_int)(
                (135, uxtheme)
            )
            flush_menu_themes = ctypes.WINFUNCTYPE(None)((136, uxtheme))
            set_preferred_app_mode(2)
            flush_menu_themes()
        except Exception:
            pass

        comctl32.InitCommonControls()
        hinst = kernel32.GetModuleHandleW(None)
        class_name = "ScrcpyTrayHiddenWnd"
        self.wnd_proc_cb = WNDPROCTYPE(self.wnd_proc)

        wc = WNDCLASS()
        wc.lpfnWndProc = self.wnd_proc_cb
        wc.hInstance = hinst
        wc.lpszClassName = class_name
        user32.RegisterClassW(ctypes.byref(wc))

        self.hwnd = user32.CreateWindowExW(
            0, class_name, "ScrcpyTray", 0, 0, 0, 0, 0, None, None, hinst, None
        )
        user32.SetTimer(self.hwnd, 1, 16, None)

        hicon = create_hicon_from_png_base64(ICON_BASE64)
        self.nid = NOTIFYICONDATA()
        self.nid.cbSize = ctypes.sizeof(NOTIFYICONDATA)
        self.nid.hWnd = self.hwnd
        self.nid.uID = 1
        self.nid.uFlags = NIF_MESSAGE | NIF_ICON | NIF_TIP
        self.nid.uCallbackMessage = WM_TRAYICON
        self.nid.hIcon = hicon
        self.nid.szTip = "Scrcpy Mod"

        shell32.Shell_NotifyIconW(NIM_ADD, ctypes.byref(self.nid))

        threading.Thread(target=self.start_scrcpy, daemon=True).start()

        msg = wintypes.MSG()
        while user32.GetMessageW(ctypes.byref(msg), None, 0, 0) > 0:
            user32.TranslateMessage(ctypes.byref(msg))
            user32.DispatchMessageW(ctypes.byref(msg))

if __name__ == "__main__":
    app = ScrcpyTrayApp()
    app.run()
