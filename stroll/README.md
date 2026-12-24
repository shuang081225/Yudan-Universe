# 日本散步

![鱼蛋走过雪夜的拉面店，头上冒出一碗拉面](preview.png)

傍晚飘着小雪，鱼蛋走过一条小商店街。拉面店、旧书店、钱汤、鸟居、香烟铺，走到头又是拉面店。它每次路过都会想到拉面，但没有进去。

[循环动图](stroll.gif) · [无声 MP4](stroll.mp4) · 12 秒，20 帧/秒，共 240 帧

## 重新渲染

需要 Python 3.12、带 libx264 的 FFmpeg 和 Noto CJK 字体（Ubuntu 安装 `fonts-noto-cjk` 与 `fonts-noto-cjk-extra`）。角色图读取仓库里的[左侧面三视图](../turnaround/left.png)，请保留目录结构。从仓库根目录执行

```bash
cd stroll
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
bash render.sh
```

输出在 `out/`，再次运行会覆盖。字体在别处时用 `FONT_DIR=/path/to/noto bash render.sh`。

## 改动画

| 想改的部分 | 入口 |
| --- | --- |
| 走路的步子、起伏和眨眼 | `street.py` 的 `foot`、`yudan` |
| 店铺、招牌和树 | `the street` 一节，每家店有编号注释 |
| 天空和富士山 | `bands`、`fuji` |
| 灯笼、猫、雪和拉面泡泡 | `frame` |

街道总长 480 像素，每帧前进 2 像素，240 帧刚好走完一圈。改长度或速度时，请让两者继续对得上，否则循环会跳。执行 `python street.py 60 196` 可把这两帧拼成 `v.png`。

## 署名与许可

**shuang081225** 创作鱼蛋宇宙，提出让它去日本街头散步。**ChatGPT（OpenAI）** 绘制[斗笠鱼蛋像素三视图](../turnaround/)，本作拆分其左侧面图制作走路动作。**Claude（Anthropic）** 编写街道场景和动画。

代码和动画沿用仓库的 [MIT 许可](../LICENSE)。
