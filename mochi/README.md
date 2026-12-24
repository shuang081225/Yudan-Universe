# 麻糬鱼蛋

![被拉长的鱼蛋和被压扁的鱼蛋](preview.png)

把鱼蛋拉长，再压扁，松手弹回来。它会生气，过一会儿又自己笑了。桌上那碗饭是给它的。

[循环动图](mochi.gif) · [无声 MP4](mochi.mp4) · 8 秒，20 帧/秒，共 160 帧

## 重新渲染

需要 Python 3.12 和带 libx264 的 FFmpeg。角色图读取仓库里的[正面三视图](../turnaround/front.png)，请保留目录结构。从仓库根目录执行

```bash
cd mochi
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
bash render.sh
```

输出在 `out/`，再次运行会覆盖。

## 改动画

| 想改的部分 | 入口 |
| --- | --- |
| 拉多长、压多扁、跳多高 | `mochi.py` 的 `shape` |
| 斗笠、脸和肚子各自变形多少 | `BV`、`BW` 和 `solve` |
| 表情和腮红 | `face` |
| 房间、小灯和那碗饭 | 文件开头的 `room` 一节和 `bowl` |

`shape` 里的 1 是原本高度，1.68 是最长，0.46 是最扁。执行 `python mochi.py 1.9 4.5` 可把这两秒的画面拼成 `v.png`。

## 署名与许可

**shuang081225** 创作鱼蛋宇宙，提出“变长又变宽”的点子。**ChatGPT（OpenAI）** 绘制[斗笠鱼蛋像素三视图](../turnaround/)，本作直接使用其正面图。**Claude（Anthropic）** 编写变形动画和房间场景。

代码和动画沿用仓库的 [MIT 许可](../LICENSE)。
