"""屏幕截图模块"""
import base64
from io import BytesIO
from typing import Tuple, Optional, List
from mss import mss
from PIL import Image
import numpy as np
import win32gui
import win32con


class ScreenCapture:
    def __init__(self):
        self._sct = mss()
    
    def capture_full_screen(self) -> Image.Image:
        """截取整个屏幕"""
        screenshot = self._sct.grab(self._sct.monitors[0])
        return Image.frombytes("RGB", screenshot.size, screenshot.bgra, "raw", "BGRX")
    
    def capture_region(self, x: int, y: int, width: int, height: int) -> Image.Image:
        """截取指定区域"""
        monitor = {"left": x, "top": y, "width": width, "height": height}
        screenshot = self._sct.grab(monitor)
        return Image.frombytes("RGB", screenshot.size, screenshot.bgra, "raw", "BGRX")
    
    def capture_active_window(self) -> Tuple[Image.Image, str]:
        """截取当前激活窗口，返回(图片, 窗口标题)"""
        hwnd = win32gui.GetForegroundWindow()
        title = win32gui.GetWindowText(hwnd)
        left, top, right, bottom = win32gui.GetWindowRect(hwnd)
        width = right - left
        height = bottom - top
        img = self.capture_region(left, top, width, height)
        return img, title
    
    def capture_window(self, title: str, exact: bool = False) -> Tuple[Image.Image, str, bool]:
        """截取指定窗口，返回(图片, 窗口标题, 是否成功)"""
        import window as window_mgr
        try:
            hwnd = window_mgr.find_window(title, exact)
            if hwnd:
                win_title = win32gui.GetWindowText(hwnd)
                left, top, right, bottom = win32gui.GetWindowRect(hwnd)
                width = right - left
                height = bottom - top
                img = self.capture_region(left, top, width, height)
                return img, win_title, True
        except Exception as e:
            pass
        return None, title, False
    
    def capture_by_hwnd(self, hwnd: int) -> Tuple[Image.Image, str, bool]:
        """通过窗口句柄截取"""
        try:
            if win32gui.IsWindow(hwnd):
                win_title = win32gui.GetWindowText(hwnd)
                left, top, right, bottom = win32gui.GetWindowRect(hwnd)
                width = right - left
                height = bottom - top
                img = self.capture_region(left, top, width, height)
                return img, win_title, True
        except Exception as e:
            pass
        return None, "", False
    
    def capture_to_bytes(self, format: str = "PNG") -> bytes:
        """截取并返回bytes"""
        img = self.capture_full_screen()
        buffer = BytesIO()
        img.save(buffer, format=format)
        return buffer.getvalue()
    
    def capture_to_base64(self, format: str = "PNG") -> str:
        """截取并返回base64"""
        img_bytes = self.capture_to_bytes(format)
        return base64.b64encode(img_bytes).decode()
    
    def get_monitors(self) -> List[dict]:
        """获取所有显示器信息"""
        return self._sct.monitors
    
    def get_primary_monitor(self) -> dict:
        """获取主显示器"""
        return self._sct.monitors[0]


screen = ScreenCapture()
