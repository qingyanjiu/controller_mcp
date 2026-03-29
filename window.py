"""窗口管理模块"""
import win32gui
import win32con
import win32process
import psutil
from typing import List, Optional, Dict


def get_window_title(hwnd: int) -> str:
    """获取窗口标题"""
    return win32gui.GetWindowText(hwnd)


def get_all_windows() -> List[Dict]:
    """获取所有窗口列表"""
    windows = []
    
    def enum_handler(hwnd, ctx):
        if win32gui.IsWindowVisible(hwnd):
            title = win32gui.GetWindowText(hwnd)
            if title:
                try:
                    _, pid = win32process.GetWindowThreadProcessId(hwnd)
                    process = psutil.Process(pid)
                    exe_name = process.name()
                except:
                    exe_name = "Unknown"
                windows.append({
                    "hwnd": hwnd,
                    "title": title,
                    "exe": exe_name
                })
    
    win32gui.EnumWindows(enum_handler, None)
    return windows


def find_window(title: str, exact: bool = False) -> Optional[int]:
    """查找窗口"""
    hwnd = None
    
    def enum_handler(h, ctx):
        nonlocal hwnd
        try:
            if not win32gui.IsWindowVisible(h):
                return
            window_title = win32gui.GetWindowText(h)
            if window_title:
                if exact:
                    if window_title == title:
                        hwnd = h
                        return False
                else:
                    if title.lower() in window_title.lower():
                        hwnd = h
                        return False
        except:
            pass
    
    try:
        win32gui.EnumWindows(enum_handler, None)
    except:
        pass
    return hwnd


def activate_window(hwnd: int) -> bool:
    """激活窗口"""
    if win32gui.IsIconic(hwnd):
        win32gui.ShowWindow(hwnd, win32con.SW_RESTORE)
    win32gui.SetForegroundWindow(hwnd)
    return True


def activate_window_by_title(title: str, exact: bool = False) -> Dict:
    """通过标题激活窗口"""
    hwnd = find_window(title, exact)
    if hwnd:
        activate_window(hwnd)
        return {"success": True, "hwnd": hwnd, "title": get_window_title(hwnd)}
    return {"success": False, "error": f"Window not found: {title}"}


def minimize_window(hwnd: int):
    """最小化窗口"""
    win32gui.ShowWindow(hwnd, win32con.SW_MINIMIZE)


def maximize_window(hwnd: int):
    """最大化窗口"""
    win32gui.ShowWindow(hwnd, win32con.SW_MAXIMIZE)


def restore_window(hwnd: int):
    """还原窗口"""
    win32gui.ShowWindow(hwnd, win32con.SW_RESTORE)


def close_window(hwnd: int):
    """关闭窗口"""
    win32gui.PostMessage(hwnd, win32con.WM_CLOSE, 0, 0)
