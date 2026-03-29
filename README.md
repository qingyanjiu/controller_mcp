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

### 方式2: MCP配置 (Claude Desktop)
将 `mcp.json` 的内容添加到你的MCP配置文件 `claude_desktop_config.json` 中。

### 方式3: uvx 运行
```bash
uvx mcp run main.py
```

## 可用工具

### 键盘操作
- `key_press` - 按下并释放按键
- `key_down` - 按住按键
- `key_up` - 释放按键
- `type_text` - 输入文本
- `hotkey` - 组合键

### 鼠标操作
- `mouse_move` - 移动鼠标
- `mouse_click` - 点击鼠标
- `mouse_right_click` - 右键点击
- `mouse_drag` - 拖拽
- `scroll` - 滚动
- `get_mouse_position` - 获取鼠标位置
- `get_screen_size` - 获取屏幕分辨率

### 截图操作
- `capture_screen` - 截取整个屏幕
- `capture_region` - 截取指定区域
- `get_monitor_info` - 获取显示器信息

## 示例

让AI帮你打开浏览器:
```
1. type_text("https://www.google.com")
2. key_press("enter")
```

让AI点击屏幕某处:
```
1. capture_screen() - 先看屏幕
2. mouse_click(x=500, y=300)
```
