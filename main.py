"""MCP Input Controller Server"""
import base64
import os
from pathlib import Path
from datetime import datetime
from io import BytesIO
from typing import Optional
from PIL import Image
from mcp.server.fastmcp import FastMCP

from controller import controller
from screenshot import screen
import window as window_mgr

mcp = FastMCP("Input Controller")

# ============ 键盘操作 ============

@mcp.tool()
def key_press(key: str):
    """按下并释放按键"""
    controller.key_press(key)
    return {"success": True, "action": "key_press", "key": key}

@mcp.tool()
def key_down(key: str):
    """按住按键"""
    controller.key_down(key)
    return {"success": True, "action": "key_down", "key": key}

@mcp.tool()
def key_up(key: str):
    """释放按键"""
    controller.key_up(key)
    return {"success": True, "action": "key_up", "key": key}

@mcp.tool()
def type_text(text: str, interval: float = 0.0):
    """输入文本"""
    controller.type_text(text, interval)
    return {"success": True, "action": "type_text", "text": text}

@mcp.tool()
def hotkey(*keys: str):
    """组合键，如 hotkey("ctrl", "c")"""
    controller.hotkey(*keys)
    return {"success": True, "action": "hotkey", "keys": list(keys)}

# ============ 鼠标操作 ============

@mcp.tool()
def mouse_move(x: int, y: int, duration: float = 0.0):
    """移动鼠标到指定位置"""
    controller.mouse_move(x, y, duration)
    return {"success": True, "action": "mouse_move", "x": x, "y": y}

@mcp.tool()
def mouse_click(x: Optional[int] = None, y: Optional[int] = None, button: str = "left", clicks: int = 1):
    """点击鼠标"""
    controller.mouse_click(x, y, button, clicks)
    return {"success": True, "action": "mouse_click", "x": x, "y": y, "button": button}

@mcp.tool()
def mouse_right_click(x: Optional[int] = None, y: Optional[int] = None):
    """右键点击"""
    controller.mouse_right_click(x, y)
    return {"success": True, "action": "mouse_right_click", "x": x, "y": y}

@mcp.tool()
def mouse_drag(start_x: int, start_y: int, end_x: int, end_y: int, 
               duration: float = 0.0, button: str = "left"):
    """鼠标拖拽"""
    controller.mouse_drag(start_x, start_y, end_x, end_y, duration, button)
    return {"success": True, "action": "mouse_drag", "start": (start_x, start_y), "end": (end_x, end_y)}

@mcp.tool()
def scroll(clicks: int):
    """滚动鼠标，正数向上，负数向下"""
    controller.scroll(clicks)
    return {"success": True, "action": "scroll", "clicks": clicks}

@mcp.tool()
def get_mouse_position():
    """获取当前鼠标位置"""
    x, y = controller.get_mouse_position()
    return {"success": True, "x": x, "y": y}

@mcp.tool()
def get_screen_size():
    """获取屏幕分辨率"""
    width, height = controller.screen_size
    return {"success": True, "width": width, "height": height}

# ============ 截图操作 ============

@mcp.tool()
def capture_active_window():
    """截取当前激活窗口，返回base64编码的图片"""
    img, title = screen.capture_active_window()
    buffer = BytesIO()
    img.save(buffer, format="PNG")
    img_base64 = base64.b64encode(buffer.getvalue()).decode()
    filepath = _save_img(img, "window")
    return {"success": True, "image": img_base64, "path": filepath, "window_title": title}

SCREENSHOTS_DIR = Path(__file__).parent / "screenshots"
SCREENSHOTS_DIR.mkdir(exist_ok=True)


def _save_img(img: Image.Image, prefix: str) -> str:
    """保存图片到screenshots目录"""
    filename = f"{prefix}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
    filepath = SCREENSHOTS_DIR / filename
    img.save(filepath)
    return str(filepath)


@mcp.tool()
def get_monitor_info():
    """获取显示器信息"""
    monitors = screen.get_monitors()
    return {"success": True, "monitors": monitors}

# ============ 窗口操作 ============

@mcp.tool()
def list_windows():
    """列出所有窗口"""
    windows = window_mgr.get_all_windows()
    return {"success": True, "windows": windows[:50]}

@mcp.tool()
def activate_window(title: str, exact: bool = False):
    """激活窗口（通过标题模糊匹配）"""
    return window_mgr.activate_window_by_title(title, exact)

@mcp.tool()
def minimize_window(title: str):
    """最小化窗口"""
    hwnd = window_mgr.find_window(title)
    if hwnd:
        window_mgr.minimize_window(hwnd)
        return {"success": True, "title": title}
    return {"success": False, "error": f"Window not found: {title}"}

@mcp.tool()
def maximize_window(title: str):
    """最大化窗口"""
    hwnd = window_mgr.find_window(title)
    if hwnd:
        window_mgr.maximize_window(hwnd)
        return {"success": True, "title": title}
    return {"success": False, "error": f"Window not found: {title}"}

@mcp.tool()
def close_window(title: str):
    """关闭窗口"""
    hwnd = window_mgr.find_window(title)
    if hwnd:
        window_mgr.close_window(hwnd)
        return {"success": True, "title": title}
    return {"success": False, "error": f"Window not found: {title}"}


if __name__ == "__main__":
    mcp.run(transport="stdio")
