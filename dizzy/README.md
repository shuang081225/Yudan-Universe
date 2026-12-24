# 晕雪球 · 狂暴版鱼蛋

![鱼蛋在水晶球里两眼转圈，头顶绕着星星](preview.png)

《炉火之夜》的续集。红手套这次摇得太用力，鱼蛋连转三圈，斗笠滑下来盖住了脸。旁边的信自己打开，飞出一张圣诞卡。

[循环动图](dizzy.gif) · [无声 MP4](dizzy.mp4) · 12 秒，20 帧/秒，共 240 帧

## 重新渲染

需要 Python 3.12、g++、带 libx264 的 FFmpeg 和 Noto CJK 字体（Ubuntu 安装 `fonts-noto-cjk` 与 `fonts-noto-cjk-extra`）。从仓库根目录执行

```bash
cd dizzy
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
bash render.sh
```

输出在 `out/`，再次运行会覆盖。内存紧张时用 `JOBS=1 bash render.sh`。字体在别处时用 `FONT=/path/to/NotoSansCJK-Black.ttc bash render.sh`。卡片文字使用该字体集合中的繁体字形。

## 改动画

| 想改的部分 | 入口 |
| --- | --- |
| 摇晃力度和频率 | `dizzy.py` 的 `motion`（请对鱼蛋好一点） |
| 晕眩、斗笠滑落和转圈 | `dizzy.py` 的 `character` |
| 头顶的星星 | `dizzy.py` 的 `stars` |
| 飞雪 | `dizzy.py` 的 `simulate` |
| 卡片上的字 | `dizzy.py` 的 `card` |
| 螺旋眼 | `fine.py` 的 `dizzy` |

执行 `python dizzy.py 3.1 6.2 9.4` 可把这几秒的画面拼成 `v.png`。

## 署名与许可

**shuang081225** 创作鱼蛋宇宙并提出制作动图。**ChatGPT（OpenAI）** 编写了[《炉火之夜》](../fireside/)的鱼蛋模型、炉火、水晶球和手套，本作沿用。**Claude（Anthropic）** 编写摇晃、晕眩、飞雪和贺卡。代码和动画沿用仓库的 [MIT 许可](../LICENSE)。
