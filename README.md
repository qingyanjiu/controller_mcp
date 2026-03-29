# Input Controller MCP

键盘鼠标控制的MCP服务，让AI能够操控你的电脑。

## 安装依赖

```bash
pip install -r requirements.txt
```

## 使用方法

### 方式1: 直接运行
```bash
python main.py
```

### 方式2: MCP配置
将 `mcp.json` 的内容添加到你的MCP配置文件：
- Claude Desktop: `claude_desktop_config.json`
- OpenCode: `~/.opencode/mcp.json`
- Cursor: `.cursor/mcp.json`

### 方式3: uv 运行
```bash
uv run python main.py
```

## 可用工具

### 键盘操作
| 工具 | 说明 |
|------|------|
| `key_press(key)` | 按下并释放按键 |
| `key_down(key)` | 按住按键 |
| `key_up(key)` | 释放按键 |
| `type_text(text, interval?)` | 输入文本 |
| `hotkey(*keys)` | 组合键，如 `hotkey("ctrl", "c")` |

### 鼠标操作
| 工具 | 说明 |
|------|------|
| `mouse_move(x, y, duration?)` | 移动鼠标 |
| `mouse_click(x?, y?, button?, clicks?)` | 点击鼠标 |
| `mouse_right_click(x?, y?)` | 右键点击 |
| `mouse_drag(start_x, start_y, end_x, end_y, duration?, button?)` | 拖拽 |
| `scroll(clicks)` | 滚动鼠标，正数向上，负数向下 |
| `get_mouse_position()` | 获取当前鼠标位置 |
| `get_screen_size()` | 获取屏幕分辨率 |

### 截图操作
| 工具 | 说明 |
|------|------|
| `capture_screen()` | 截取整个屏幕，返回base64并保存到screenshots |
| `capture_region(x, y, width, height)` | 截取指定区域 |
| `capture_active_window()` | 截取当前激活窗口 |
| `capture_window(title, exact?)` | 截取指定窗口（通过标题模糊匹配） |
| `capture_by_hwnd(hwnd)` | 通过窗口句柄截取 |
| `get_monitor_info()` | 获取显示器信息 |
| `save_screenshot(filename?)` | 保存截图到screenshots目录 |

### 窗口操作
| 工具 | 说明 |
|------|------|
| `list_windows()` | 列出所有窗口 |
| `activate_window(title, exact?)` | 激活窗口（通过标题模糊匹配） |
| `minimize_window(title)` | 最小化窗口 |
| `maximize_window(title)` | 最大化窗口 |
| `close_window(title)` | 关闭窗口 |

## 常用按键

- `win` - Windows键
- `ctrl`, `alt`, `shift` - 修饰键
- `enter`, `space`, `tab` - 功能键
- `a`, `b`, `c`... - 字母键
- `f1`, `f2`... - 功能键
- `up`, `down`, `left`, `right` - 方向键

## 示例

让AI打开浏览器:
```
1. type_text("https://www.google.com")
2. key_press("enter")
```

让AI点击屏幕某处:
```
1. capture_screen() - 先看屏幕
2. mouse_click(x=500, y=300)
```

让AI操作特定窗口:
```
1. activate_window("Notepad")
2. capture_active_window()
3. type_text("Hello World")
```
