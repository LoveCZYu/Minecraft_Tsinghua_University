# 构建说明 · Build notes

## 运行条件

制作环境为 Windows、Python 3.13、Java 21、MSYS2 UCRT64 的 GNU C++ 及 FFmpeg。游览存档无需运行生成器。游戏内路线来自数据包，Java 模组提供可选的动态轿厢。

| 路径 | 内容 |
| --- | --- |
| `data/` | 校园矢量轮廓、局部树冠高度、楼高估值、房间坐标与字体许可 |
| `engine/` | 世界建造、原版 Anvil 文件导出、地理对照、相机渲染、路线计算 |
| `elevator/` | Java 版 Fabric 电梯模组和独立构建脚本 |
| `docs/` | 可直接静态托管的项目页及精简图片版导览 |
| `docs/tour/audit/` | 逐栋、入口、楼层、乘梯和轮廓数据 |
| `work/`、`releases/` | 本地生成的中间文件和制成品，默认不进入 Git |

## 生成存档

从仓库根目录执行下列命令。结果在 `work/Tsinghua`。生成器不会把存档放入游戏安装目录。第一次制作时使用空的工作目录，不要把玩过的世界放进去。

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe build_campus.py world read zip
```

`world` 生成方块、实体、资源包、坐标簿和电梯表。主要输出为 Java 1.21.1 存档。两份中间体素数组各需约 1.25 GB。地理数据与字体直接随仓库提供，需注意各自的许可。

`read` 重新读取保存后的区块，计算开口、分层连通、可通行路线及投影差异。生成的 CSV 位于 `audit`。修改建筑后需同时更新楼层、传送点和轿厢目录。

## 家具存档

完成上面的普通存档与路线导出后执行下列命令。

```powershell
python build_campus.py furniture furniture_zip
```

`furniture` 将书桌、座椅等预留位置转换成两款模组的方块标识，为教学空间写入自制外观。结果在 `work/Furnished`，打包后解压出的目录名是 `Tsinghua_Furniture`。为复查实际保存的路线，转换后再次读取家具世界。`seat_points` 在每间教室找出与室内步行图相接的座位，生成家具版座位簿。两款模组的 JAR 仅在进入游戏时需要。保留约 6 GB 可用空间放置体素数组，制作全景和视频需要更多空间。

`data/classrooms.json` 保存房间编号、拟合的方格范围和公开全景编号，`data/class_sources.json` 与 `data/campus_sources.json` 保存校方链接。路线上未能确认的现实位置在导览中有说明。游戏实坐和实乘的 CSV 来自实机取景，生成世界不会自动产生游玩记录。

## 电梯

用 Fabric Loader 在 Java 1.21.1 上加载过至少一次 Fabric API，确保本地实例已有 `.fabric/remappedJars` 和 `.fabric/processedMods`。第一个参数是包含该目录和 `libraries` 的游戏实例。使用 Java 21，确认 `java` 与 `javac` 都在路径中。

```powershell
python elevator/build.py "D:\Games\Minecraft\.minecraft"
```

构建脚本从 Fabric Maven 获取 Yarn 映射和 Tiny Remapper，将安装目录中已有的类库用于本地编译。发行 JAR 只打包本项目的类、停层表、清单和许可。地图及电梯表改动后需重新编译。模组通过本地图的数据包标识启用，其他世界不启用。

## 全景和项目页

```powershell
python build_campus.py guide
python engine/publish_tour.py web
python engine/publish_tour.py offline
```

导览依赖 `read` 的结果。渲染器使用 OpenMP、Windows 二进制流与本机的微软雅黑、华文楷体、Consolas 等字体。所有 360° 画面和逐栋取景从世界投影和方块数据重新绘制，需要较多时间与额外磁盘空间。导览全景按需从本地脚本载入，浏览器不需要连接后台。Web 版降低单张图片分辨率，离线版保留高分辨率全景。首页的实机录像与文字说明由项目页单独维护。

`footways.py` 和 `footways.cpp` 读取台阶、楼梯、铺装及建筑轮廓，按半格高差求户外路线。`approach_map.py` 生成 `walk.html`。座位照片位于 `docs/tour/previews/seatviews`，来自单独的游戏拍摄。全新构建沿用发布的照片，房间改动后需对相应教室重新取景。

## 影片

`engine/campus_movie.py` 给出 24 段相机运动路径。可用 `python build_campus.py renderer movie` 重新生成不带字的独立渲染素材，再执行 `python engine/film_edit.py` 输出双语片名与字幕。此流程默认静音。剪辑工具接受 `--frames` 指向按镜头和帧号整理的实机 PNG 序列，`--score` 可选用有权使用的音频，`--renders` 可改变渲染文件夹。每段实机图像按 `gate-0000.png` 这样的文件名连续编号。

发布的影片使用了 15 段本地游戏录制和 9 段独立渲染，逐镜清单见 [shotlist.json](docs/media/shotlist.json)。没有随仓库分发客户端、启动器设置、账号资料、第三方游戏模组及录制用原始工程。默认重建的独立渲染片与已发布影片在材质、天空、灯光和配乐上会有区别。

## English

The published world works without the build toolchain. To regenerate it, use Python 3.13 on Windows, install `requirements.txt` and run `python build_campus.py world read zip` from the repository root. Keep saves you have played outside `work/Tsinghua`. The export is a normal 1.21.1 single-player world. The readback stage computes a footprint comparison and traversable routes from the actual Anvil files.

The Fabric build needs Java 21 and an existing Fabric 1.21.1 installation launched once with Fabric API. Run `python elevator/build.py <instance-folder>`. This step uses Yarn and Tiny Remapper from Fabric Maven. Game classes remain local. Rebuild the JAR when changing shaft locations.

For the atlas, install MSYS2 UCRT64 GCC with OpenMP, make the indicated Windows fonts available and run `python build_campus.py guide`. Run `python engine/publish_tour.py web` or `python engine/publish_tour.py offline` to package it. The site is a static tree rooted at `docs/`. No application server or API key is required.

FFmpeg with H.264/AAC support is needed for video editing. The renderer can produce the 24 camera moves independently. The released film includes separately captured in-game footage and an original soundtrack. Local raw footage and editing intermediates are excluded from the repository. See [credits](CREDITS.md).

After `world read`, run `python build_campus.py furniture furniture_zip` for the Fabric world. The build only writes identifiers and original campus geometry. Install both furniture mods at play time. See [PLAY.md](PLAY.md) for the versions. The in-game seating and lift observations are separate from the build.
