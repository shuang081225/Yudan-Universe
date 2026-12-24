# 鱼蛋开源宇宙

一只把锅戴在头上的蓝白小鲸鱼。摘下锅，今天的饭就有着落了吗？

![《鱼姬的雪夜》中，鱼蛋捧着一只带裂纹的旧碗](preview/snow.png)

| 呼吸待机 | 给口饭吃吧 | 饭饭！ |
| --- | --- | --- |
| ![待机](preview/idle.gif) | ![讨饭](preview/meal.gif) | ![表情](preview/fan.gif) |

## 渲染动画

在 Ubuntu 或 Windows 的 Ubuntu WSL 中，进入项目根目录，运行以下命令。需要 Node.js 18 或更新版本、FFmpeg（含 libx264 和 libass）、ImageMagick 的 convert 命令和 Noto CJK 字体。

```bash
sudo apt update
sudo apt install nodejs ffmpeg imagemagick fonts-noto-cjk
bash render.sh
```

无需安装 npm 包。文件输出到 out 目录，重复渲染会覆盖同名输出。也可以只渲染一个作品。

| 命令 | 输出 | 从哪里修改 |
| --- | --- | --- |
| `bash render.sh idle` | idle.gif · 3.2 秒 | src/idle.js 的呼吸曲线和 assets/front.png |
| `bash render.sh meal` | meal.mp4 · 11 秒 | src/film.js 的摘锅、弹跳和表情关键帧 |
| `bash render.sh fan` | fan.gif · 2.4 秒 | src/meme.js 的三拍节奏和 src/words.sh 的文字 |
| `bash render.sh snow` | snow.mp4 · 10 秒 | src/actor.js 的动作、src/scene.js 的镜头与飘雪、src/words.ass 的字幕 |

角色动画用 JavaScript 逐帧绘制。各短片的角色脚本彼此独立，可以单独改动。预览栏的讨饭动图是视频的缩小版。

## 许可与素材

本项目代码、鱼蛋角色原创美术和本项目有权授权的随附素材均按 [MIT 许可证](LICENSE) 发布。使用或分发时请保留版权和许可声明。

鱼蛋造型基于作者提供的正面图。雪夜街景和风声由生成式工具辅助制作。外部工具和字体未随项目分发，各自适用原有许可。
