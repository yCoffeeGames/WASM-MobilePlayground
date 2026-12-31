# Airfield Afterglow

[打开在线展示](https://ycoffeegames.github.io/WASM-MobilePlayground/)

一个使用 Unreal Engine 5.9 WebGPU 的机场美术展示关卡。操控原版 Sparrow 自由漫游，在展台查看 Sparrow 的 Autumn Fire（秋焰）红金造型和待机动画，沿跑道走入琥珀色标记的观景区观看烟花。请使用支持 WebGPU 的新版浏览器并直接在顶层标签页打开。

加载画面会显示关卡进度和起步区纹理准备情况。进入场景前，游戏会优先加载 Sparrow、展台和附近跑道的纹理，并按当前渲染路径预热角色、机场与烟花的 WebGPU 管线。准备阶段有超时保护，远景仍按需加载。

| 操作 | 键鼠 | 触屏 |
| --- | --- | --- |
| 移动、转向 | WASD、鼠标左键拖动或方向键 | 左侧按住后拖动、右侧滑动 |
| 跑步、跳跃 | Shift、空格 | 跑步、跳跃按钮 |
| 秋焰、机场、烟花 | 1、2、3 | 底部观测点 |
| 返回自由漫游 | F | 漫游 |
| 画质与音量 | Q 循环画质，右上角设置音量 | 右上角菜单 |
| 隐藏性能面板 | H | 隐藏 / 显示 |

每次改变观测点或画质后，先预热 5 秒，再采样 30 秒。平均 FPS、最低 FPS、1% Low 和 P95 帧时来自 UE 游戏帧。采样完成后实时曲线继续滚动。可重新采样，并将本次页面中的结果导出 CSV。建议锁定同一视角和窗口大小比较。可在 URL 后加 `?tier=forward` 或 `?tier=deferred` 请求对应渲染路径，实际选择取决于设备。

首次联网启动后请等待场景完全加载，再测试离线。Android Chrome 可在菜单中选择安装应用，iOS Safari 可通过分享菜单添加到主屏幕。请横屏使用。浏览器与设备的 WebGPU 支持、可用内存和缓存策略均可能影响运行。

## 移动端画质

触屏画布的像素密度上限为 3 倍，切换画质时 3D 场景的渲染比例会改变，触控区域和界面大小保持不变。左上角百分比以画布为基准，× 表示每个 CSS 像素对应的渲染像素数。默认仍为中档，已保存的选择会保留。

| 画质 | 3 倍屏幕 | 852 × 393 视口的目标尺寸 | 2 倍屏幕 | 桌面渲染比例 |
|---|---:|---:|---:|---:|
| 低 | 1× | 852 × 393 | 1× | 60% |
| 中 | 1.5× | 1278 × 590 | 1.25× | 75% |
| 高 | 2× | 1704 × 786 | 1.5× | 90% |
| 极高 | 3× | 2556 × 1179 | 2× | 100% |

### iPhone 和 iPad

分辨率倍率保持不变，iOS 的低、中、高、极高档同时跟踪 1、2、3、4 组烟花，对应最短发射间隔为 3.45、1.74、1.16、0.88 秒。升空尾迹最多保留 1.75 秒，爆炸效果最多保留 4.5 秒。iOS 使用 FXAA、较低的级联阴影分辨率和独立的 GPU 上传缓冲区复用策略。比较性能时，请同时记录平台、画质、窗口尺寸和观测点。

左侧摇杆以按下处为中心，向上拖动前进。右指同时滑动即可转向，越过分区仍保留各自的控制。切换观测点不会搬动角色。选择「03 烟花」会播放观景区效果，返回漫游后继续按实际位置触发。若出现错误，下载日志会附有近几次的坐标、移动轴、相机朝向、触控中断次数、帧间隔、特效和上传统计。

实际尺寸随窗口和设备变化。极高档会显著增加 GPU 负载，若持续发热或掉帧可切回高档。旧版 PWA 请联网打开，等待更新后关闭该站点全部窗口并重新打开。

## 发布与验证

此仓库只包含打包的应用与部署脚本。main 分支使用 Git LFS 管理 dist/game.zip。GitHub Actions 拉取真实归档、验证 SHA-256、检查站点大小和入口、解包后上传至 Pages。请使用 GitHub Actions 作为 Pages 来源。LFS 下载与存储计入仓库所有者的配额。

全新克隆后执行 `git lfs pull` 和 `python prepare.py`（Python 3.11+），将生成 site 目录。预览需通过 localhost 或 HTTPS 提供服务，支持 JavaScript MIME 与 Range。页面复用 UE Service Worker 实现隔离，不能直接以 file 协议运行。

Unreal Engine is a trademark or registered trademark of Epic Games, Inc. in the United States of America and elsewhere. Unreal Engine, Copyright 1998–2026, Epic Games, Inc. All rights reserved. Third-party models, textures and effects remain the property of their respective owners.
