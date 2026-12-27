---
name: yudan-stickers
description: 制作鱼蛋与代鲤的像素动态表情包。用于导出透明循环 GIF，替换短字幕，或在现有角色基础上设计新的动作。支持震惊了、自闭了、装死、好耶、我不同意、必须严查。
---

# 鱼蛋与代鲤动态表情

确认角色和动作。蓝发蓝鳍是鱼蛋（Yudan），白发、红瞳、红须、红鳍的是代鲤（Daili）。代鲤的[原始造型参考（正面与背面）](../../daili/reference.png)优先于现有像素二次创作；现有绘图程序属于像素衍生版本，并非原始设定。两人共有「震惊了」「自闭了」「装死」「好耶」。代鲤另有「我不同意」「必须严查」。未指定字幕时保留默认文字，并同时提供无字版。

## 生成

使用 Python 3.10 或更高版本，安装本目录 requirements.txt。用本文件所在目录定位 scripts/render.py，输出目录选择用户项目中的新目录。示例在本目录运行。

```sh
python scripts/render.py --character 代鲤 --action 必须严查 --out output
python scripts/render.py --character 鱼蛋 --action 装死 --mode caption --text 我没醒 --out custom
```

完整参数见 README.md。指定中文字体时可用 --font 和 --index。不要在用户要文字时默默退回无字版。输出存在时换目录，除非用户明确要替换。

## 新动作

先确定起势、动作峰值、回弹和复位的时刻。参考 scripts/yudan.py 的 draw 或 scripts/daili.py 的 frame 实现新动作，另设名称和字幕，并在 scripts/render.py 的 SETS 注册。注意两个角色函数的参数顺序不同。保留原有选项。保持锅沿与头顶、鳍与道具的接触关系。给发梢、鱼须、铁盆设置略有延迟的回弹。脚掌落地时固定脚底高度。

## 验收

重新打开 GIF，检查透明背景、白边、文字、总时长与无限循环。抽看首尾、峰值和快速变化的几帧。确认没有出框、残影或字幕遮挡。修改程序后运行 python scripts/test_render.py。返回实际生成的文件，批量交付可另打 ZIP。
