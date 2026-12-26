# 鱼蛋和代鲤的像素表情包

| 我不同意 | 必须严查 |
| --- | --- |
| ![代鲤跺脚](../../daili/disagree.gif) | ![代鲤举起放大镜](../../daili/inspect.gif) |

从仓库根目录进入 `skills/yudan-stickers`。需要 Python 3.10+ 和 Pillow。可以直接运行脚本，也可以把本目录完整复制到自己的 Codex 技能目录（例如 `~/.codex/skills/yudan-stickers`），保留 [SKILL.md](SKILL.md)、素材和脚本。

```sh
python -m pip install -r requirements.txt
python scripts/render.py --character 代鲤 --action 必须严查 --out inspect
python scripts/render.py --character 鱼蛋 --action 好耶 --mode plain --out happy
python scripts/render.py --character 代鲤 --action 装死 --text 没看见 --mode caption --out custom
python scripts/render.py --out all-stickers
```

最后一条命令导出 20 个透明 GIF。默认同时生成有字版和无字版。单选 `--mode plain` 或 `--mode caption` 可只导出一种。省略角色会匹配所有支持该动作的角色。字幕限 1–5 个可打印字符，金色强调位置沿用原动画。文件名按角色和动作生成，重复运行请换目录或使用 `--force` 覆盖。

| 角色 | 动作 | 画布 → 输出 | 每轮 |
| --- | --- | --- | --- |
| 鱼蛋 | 震惊了、自闭了、装死、好耶 | 160² → 480² | 72 个时间步，2.88 秒 |
| 代鲤 | 同上，另有我不同意、必须严查 | 144² → 432² | 60 个时间步，2.40 秒 |

每步 40 毫秒。编码器可能合并相邻相同帧。每帧加一像素白边，以最近邻方式放大三倍并清除上一帧的内容。

## 字体与测试

无字版不依赖字体。有字版会查找 Linux 的 Noto Sans CJK Bold、Windows 的微软雅黑粗体或 macOS 的苹方。也可自行传入 `--font "/path/to/NotoSansCJKsc-Bold.otf"`。字体集合用 `--index` 指定从 0 开始的字面编号。原版使用 NotoSansCJK-Bold.ttc 的第 2 号字面（简体中文）。字体、Pillow 和排版库版本会影响输出。

用 `python scripts/test_render.py` 在临时目录测试全部无字版。复现环境为 Python 3.12 和 Pillow 13.0.0。

## 改动作

- [鱼蛋](scripts/yudan.py) 从[透明精灵](assets/yudan.png)拆出身体与锅，按动作重绘眼睛、嘴和鳍。
- [代鲤](scripts/daili.py) 用曲线绘制头发和鱼须，独立控制尾鳍、铁盆和表情。
- [放大镜和跺脚](scripts/inspect_daili.py) 中的镜片从当前帧截取局部像素再放大。修改取样位置可以改变检查方向。
- [导出程序](scripts/render.py) 负责动作选择、字幕、轮廓、透明调色板与循环编码。渲染模块使用共享绘图状态，请按顺序生成帧。

代码和随附原创素材沿用仓库 [MIT 许可](../../LICENSE)。字体未随仓库分发。
