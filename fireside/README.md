# 炉火之夜

**shuang081225** 提出场景创意、提供角色参考并指导画面调整。**ChatGPT（OpenAI）** 根据三视图搭建鱼蛋模型，编写场景、动画和渲染代码。

![一双红手套捧起鱼蛋的水晶球](preview.png)

一段 12 秒的无声像素动画。每秒 20 帧，共 240 帧。画面按 360 × 240 绘制，再用最近邻放大。鱼蛋的身体、斗笠、发梢和尾巴由代码生成，渲染时无需下载模型或贴图。

## 重新渲染

在 Ubuntu 或 Windows 的 WSL 中，先准备 Python 3.12、venv、g++ 和带 libx264 的 FFmpeg。以下命令从仓库根目录执行。

```bash
cd fireside
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
bash render.sh
```

成片在 `out/fireside.mp4`（1440 × 960）和 `out/fireside.gif`（720 × 480）。再次运行会覆盖这两个输出文件。默认使用三个渲染进程，内存紧张时可用 `JOBS=1 bash render.sh`。测试环境为 Linux、Python 3.12 和 FFmpeg 7.1.6。

## 改动画

| 想改的部分 | 入口 |
| --- | --- |
| 鱼蛋的轮廓、五官、头发 | `fine.py` 的 `egg`、`face`、`lock` |
| 光照、遮挡和轮廓线 | `fine.cpp` 的 `draw`，每个点含位置、法线和 RGB |
| 炉火和背景虚化 | `night.py` 的 `hearth` |
| 落雪、飘带和鱼蛋转身 | `night.py` 的 `snow` 和 `globe` |
| 双手、摇晃幅度和镜头倾角 | `night.py` 的 `mitten` 和 `render` |

编译后，在本目录执行 `python fine.py` 可查看四个角度的角色图 `new.png`。执行 `python night.py` 可查看六个关键帧拼成的 `v.png`。

本目录的代码和动画沿用仓库的 [MIT 许可](../LICENSE)。原始参考图和音乐均未打包。
