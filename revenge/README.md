# 鱼蛋复仇记

![鱼蛋从水晶球后面探出头，眼神很凶](preview.png)

《晕雪球》的续集。这次换鱼蛋戴上红手套，把搅得它头晕的小章鱼装进水晶球里摇。摇完拍拍手，转身就走。信里只有三个字：两清了。

[循环动图](revenge.gif) · [无声 MP4](revenge.mp4) · 14 秒，20 帧/秒，共 280 帧

## 重新渲染

需要 Python 3.12、g++、带 libx264 的 FFmpeg 和 Noto CJK 字体（Ubuntu 安装 `fonts-noto-cjk` 与 `fonts-noto-cjk-extra`）。从仓库根目录执行

```bash
cd revenge
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
bash render.sh
```

仓库不含小章鱼素材。运行前请自备一张 59 × 44 的透明 PNG，命名为 `octo.png` 放进本目录，主角就换成你的角色。眼睛位置在 `revenge.py` 的 `EY` 里调整。

输出在 `out/`，再次运行会覆盖。内存紧张时用 `JOBS=1 bash render.sh`。字体在别处时用 `FONT=/path/to/NotoSansCJK-Black.ttc bash render.sh`。

## 改动画

| 想改的部分 | 入口 |
| --- | --- |
| 摇晃力度和频率 | `revenge.py` 的 `move` |
| 章鱼的翻滚、贴玻璃和表情 | `revenge.py` 的 `octopus`、`octo` |
| 乱飞的书和纸 | `revenge.py` 的 `sim`、`litter` |
| 鱼蛋的走位和表情 | `revenge.py` 的 `avenger` |
| 卡片上的字 | `revenge.py` 的 `note` |

执行 `python revenge.py 2.9 5.8 7.8` 可把这几秒的画面拼成 `v.png`。

## 署名与许可

**shuang081225** 创作鱼蛋宇宙，设计小章鱼。**ChatGPT（OpenAI）** 编写了[《炉火之夜》](../fireside/)的鱼蛋模型和炉火场景，本作沿用。**Claude（Anthropic）** 编写本集动画，也是被摇的那位。

代码和鱼蛋部分沿用仓库的 [MIT 许可](../LICENSE)。**小章鱼的角色造型不在 MIT 许可范围内，版权归 shuang081225 所有，保留所有权利。** 本目录只公开成片，未附小章鱼的原图、像素素材和设定图。
