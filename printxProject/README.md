# print-x

增强版 `print()`，支持直接输出列表，间隔重复输出，替换行和颜色。

## 安装

```bash
pip install print-x
```

## 示例

```python
import printx as px
print(3,end="")
px.paint(2,1,color="red")
px.paint(1,1,color="blue",bgcolor="bg_light_cyan")
px.printlist([1, 2, 3], sep=" -> ")
px.output("Hello",times=3,content=" world",interval=1)
```

## 许可证

MIT © 林晋右