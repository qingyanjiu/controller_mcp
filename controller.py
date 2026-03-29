"""键盘鼠标控制器"""
import pyautogui
import time
from typing import Tuple, Optional

pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0.05


class InputController:
    def __init__(self):
        self._screen_size = pyautogui.size()
    
    @property
    def screen_size(self) -> Tuple[int, int]:
        return self._screen_size
    
    def key_press(self, key: str):
        """按下并释放按键"""
        pyautogui.press(key)
    
    def key_down(self, key: str):
        """按住按键"""
        pyautogui.keyDown(key)
    
    def key_up(self, key: str):
        """释放按键"""
        pyautogui.keyUp(key)
    
    def type_text(self, text: str, interval: float = 0.0):
        """输入文本"""
        pyautogui.write(text, interval=interval)
    
    def hotkey(self, *keys):
        """组合键"""
        pyautogui.hotkey(*keys)
    
    def mouse_move(self, x: int, y: int, duration: float = 0.0):
        """移动鼠标"""
        pyautogui.moveTo(x, y, duration=duration)
    
    def mouse_click(self, x: Optional[int] = None, y: Optional[int] = None, 
                   button: str = "left", clicks: int = 1):
        """点击鼠标"""
        if x is not None and y is not None:
            pyautogui.click(x, y, clicks=clicks, button=button)
        else:
            pyautogui.click(x=x, y=y, clicks=clicks, button=button)
    
    def mouse_right_click(self, x: Optional[int] = None, y: Optional[int] = None):
        """右键点击"""
        self.mouse_click(x, y, button="right")
    
    def mouse_down(self, x: Optional[int] = None, y: Optional[int] = None, button: str = "left"):
        """按下鼠标"""
        pyautogui.mouseDown(x, y, button=button)
    
    def mouse_up(self, x: Optional[int] = None, y: Optional[int] = None, button: str = "left"):
        """释放鼠标"""
        pyautogui.mouseUp(x, y, button=button)
    
    def mouse_drag(self, start_x: int, start_y: int, end_x: int, end_y: int,
                  duration: float = 0.0, button: str = "left"):
        """拖拽"""
        pyautogui.moveTo(start_x, start_y)
        pyautogui.mouseDown(button=button)
        pyautogui.moveTo(end_x, end_y, duration=duration)
        pyautogui.mouseUp(button=button)
    
    def scroll(self, clicks: int):
        """滚动鼠标"""
        pyautogui.scroll(clicks)
    
    def get_mouse_position(self) -> Tuple[int, int]:
        """获取鼠标位置"""
        return pyautogui.position()


controller = InputController()
