# 清华园 · Tsinghua University in Minecraft

[项目主页](https://loveczyu.github.io/Minecraft_Tsinghua_University/)　·　[观看宣传片](https://loveczyu.github.io/Minecraft_Tsinghua_University/#film)　·　[家具版](https://loveczyu.github.io/Minecraft_Tsinghua_University/download/Tsinghua-University-Furniture-1.21.1.zip)　·　[普通版](https://loveczyu.github.io/Minecraft_Tsinghua_University/download/Tsinghua-University-Java-1.21.1.zip)　·　[English](#english)

[![从二校门出发，播放 80 秒校园短片 · Watch the 80-second campus film](docs/media/poster.jpg)](https://loveczyu.github.io/Minecraft_Tsinghua_University/#film)

从二校门出发，沿大草坪走到大礼堂，绕到近春园看荷塘。也可以推开逸夫馆内院的门，沿一层连廊走进李文正馆，或去水磨园区找一间以数学家命名的教室。

这是一个非官方的清华大学北京校园单人存档。横向按 **一格一米** 建模，原版 Java 1.21.1 可玩。浏览器导览可独立打开。

## 下载与安装

| 文件 | 用途 |
| --- | --- |
| [家具版 ZIP](https://loveczyu.github.io/Minecraft_Tsinghua_University/download/Tsinghua-University-Furniture-1.21.1.zip) | 解压到 `saves`。先装 Fabric 1.21.1 和下文的三项依赖，再开 `Tsinghua_Furniture` |
| [普通版 ZIP](https://loveczyu.github.io/Minecraft_Tsinghua_University/download/Tsinghua-University-Java-1.21.1.zip) | 解压出 `Tsinghua` 文件夹，放进所用实例的 `saves` |
| [清华园电梯 JAR](https://loveczyu.github.io/Minecraft_Tsinghua_University/download/Tsinghua-Lifts-1.1.1-fabric-1.21.1.jar) | 选装。Java 21、Fabric 1.21.1 和 [Fabric API](https://modrinth.com/mod/fabric-api/versions?g=1.21.1)，放入 `mods` |
| [离线导览 ZIP](https://github.com/LoveCZYu/Minecraft_Tsinghua_University/releases/latest/download/Tsinghua-Offline-Guide.zip) | 完整解压，打开 `Tsinghua-Guide/index.html`。含全景、楼层图、逐栋记录和视频 |
| [宣传片 MP4](https://github.com/LoveCZYu/Minecraft_Tsinghua_University/releases/latest/download/Tsinghua-University-Film-1080p.mp4) | 1080p，80 秒，24 个镜头，含中英地名与原创配乐 |

**家具版**使用 [Fabric API](https://modrinth.com/mod/fabric-api/versions?g=1.21.1)、[Another Furniture 4.0.2](https://modrinth.com/mod/another-furniture/version/8xUs6Teu) 和 [Macaw’s Furniture 3.4.1](https://modrinth.com/mod/macaws-furniture/version/x2pXgG0s)。请在首次进入前装好这三项，缺少模组时保存会丢失家具。选 **清华园 · 家具漫游**，空手右键坐下，按 Shift 起身。桌椅、柜子和窗帘的布置量仅代表游戏陈设。第三方模组须从作者处下载。

**普通版**无需模组。确认 `Tsinghua/level.dat` 直接位于存档文件夹中。保持 `resources.zip` 压缩，打开单人世界 **清华园 · Tsinghua University**，右键导览书选择地点。已有同名世界时，请给新解压的文件夹改名。[安装说明与完整命令表](PLAY.md)

## 在清华上一堂课

家具版输入 `/function qinghua:seats` 领取座位簿，选房号后会站到椅子旁边。

[六教 6A001](https://loveczyu.github.io/Minecraft_Tsinghua_University/tour/routes.html#t362/6A001) 的橙白写字板椅、[新水利馆 407](https://loveczyu.github.io/Minecraft_Tsinghua_University/tour/routes.html#t235/407) 的红色软座和[自强科技楼 5313](https://loveczyu.github.io/Minecraft_Tsinghua_University/tour/routes.html#t268/5313) 的电脑桌都可以进游戏看。[切换实机座位视角](https://loveczyu.github.io/Minecraft_Tsinghua_University/#classes) · [364 处逐间实坐记录](docs/tour/audit/逐间座位实拍.csv) · [图书馆、澜园与水磨等抽查](docs/tour/audit/座椅实坐.csv)

<a href="https://loveczyu.github.io/Minecraft_Tsinghua_University/#classes"><img src="docs/media/seat-j362_6a001.webp" width="49%" alt="六教 6A001 · Writing tablet chairs"> <img src="docs/media/seat-j235_407.webp" width="49%" alt="新水利馆 407 · Lecture theatre"></a>

[教室簿与实景](docs/tour/audit/教室与实景.csv)收录 22 个楼馆或分区的 364 处教学空间，每处都能打开校方全景。导览有 83 张楼层切面和 541 个目的地。两份存档的 364 处教学空间都能从楼门步行到达，其中 340 处有同层或乘梯走法。这是按存档方块计算的路线，和现实无障碍条件无关。房间大小、座位数量和门位仍有误差。自强、舜德两楼的 31 间教室仅按楼层和实景分区估排。

## 在校园里找路

| 想去的地方 | 浏览器导览 | 游戏内按 T 输入 |
| --- | --- | --- |
| 从二校门走到楼前 | [逸夫馆内院门](https://loveczyu.github.io/Minecraft_Tsinghua_University/tour/walk.html#b230/2) · [大礼堂](https://loveczyu.github.io/Minecraft_Tsinghua_University/tour/walk.html#b232/1) | `/function qinghua:home` |
| 家具版座位簿 | [6A001 实机视角](https://loveczyu.github.io/Minecraft_Tsinghua_University/tour/routes.html#t362/6A001) | `/function qinghua:seats` |
| 教室和报告厅 | [六教 A 区](https://loveczyu.github.io/Minecraft_Tsinghua_University/tour/routes.html#t362/6A101) · [建华楼](https://loveczyu.github.io/Minecraft_Tsinghua_University/tour/routes.html#t462/A101) | `/function qinghua:classrooms` |
| 二校门与大草坪 | [全景漫游](https://loveczyu.github.io/Minecraft_Tsinghua_University/tour/campus.html#v140) | `/function qinghua:home` |
| 逸夫馆内院门至北馆 | [一层连廊路线](https://loveczyu.github.io/Minecraft_Tsinghua_University/tour/routes.html#lib) | `/function qinghua:west` |
| 求真书院水磨园区 | [至正楼 G347](https://loveczyu.github.io/Minecraft_Tsinghua_University/tour/routes.html#qz/G347) · [华罗庚 LG044](https://loveczyu.github.io/Minecraft_Tsinghua_University/tour/routes.html#qz/LG044) | `/function qinghua:rooms` |
| 照澜院与澜园 | [从市场到餐厅](https://loveczyu.github.io/Minecraft_Tsinghua_University/tour/routes.html#lan) | `/function qinghua:lan` |
| 北体育馆冰场 | [地下二层](https://loveczyu.github.io/Minecraft_Tsinghua_University/tour/routes.html#gym) | `/function qinghua:rink` |
| 电梯 | [电梯目录与位置依据](https://loveczyu.github.io/Minecraft_Tsinghua_University/tour/lifts.html) | `/function qinghua:lifts` |

<p align="center">
<img src="docs/media/mc-west.webp" alt="图书馆西馆内院门 · Yifu Library courtyard entrance" width="49%">
<img src="docs/media/mc-north.webp" alt="李文正馆题字 · North Library" width="49%">
<br>
<img src="docs/media/mc-panel.webp" alt="电梯选层 · Lift panel" width="49%">
<img src="docs/media/mc-ice.webp" alt="北体冰场 · Ice rink" width="49%">
</p>

选装模组后，进入轿厢在面板上选层。原版可以踩金色方块，在聊天栏点击楼层文字传送。已在本地单人游戏中完成 [135 处电梯实机试乘](docs/tour/audit/电梯实乘.csv)。每处从首层乘至一个目标层，记录选层、途中和下客位置。

## 范围和误差

- [逐栋核对](https://loveczyu.github.io/Minecraft_Tsinghua_University/tour/catalog.html)收录 **796 个轮廓**。其中 681 个中心落在主校界及五道口金融学院地块，11 个在水磨，104 个属于衔接街区。轮廓包含楼翼、看台、棚架及连廊。292 处缺少可确认的名称，保留索引。
- [入口清单](docs/tour/audit/入口清单.csv)记录 1,473 个游戏入口点，宽门组可以有多个点。1,412 个点的具体门位含推定。468 条墙面、门楣或围挡标识可看重绘图。题字笔迹、尺寸、颜色和安装位置均有近似。
- 135 处游戏电梯共 854 个停层。22 处有图示或文字指路，另有 3 处仅能确认楼里有电梯，110 处为游戏通行补设。部分建筑仍只有楼梯。资料未覆盖的室内属于按用途布置的近似空间。
- 从导出的区域文件重读方块，按屋面和结构投影对照 OpenStreetMap 轮廓。主校界内 645 处常规对象的交并比中位数为 **91.1%**。屋檐、台阶、连廊和施工区会影响结果。指标衡量模型与输入底图的吻合程度，不能当成实地测量精度。[方法与差异](ALIGNMENT.md) · [轮廓记录](docs/tour/audit/轮廓比对.csv)
- [全园地图](docs/tour/清华园全图.png)和 164 个全景由存档独立渲染。宣传片结合 15 个光影实拍镜头和 9 个独立渲染镜头。[逐镜清单](docs/media/shotlist.json)

[生成和编译说明](BUILD.md)　·　[资料来源与许可](CREDITS.md)　·　[问题反馈](https://github.com/LoveCZYu/Minecraft_Tsinghua_University/issues)

反馈时可以写楼名、楼层、朝向和导览中的编号。欢迎提供有权分享的现状照片、平面图链接或公开资料。请移除个人信息和非公开内容。

---

## English

[Project page](https://loveczyu.github.io/Minecraft_Tsinghua_University/?lang=en) · [Watch the film](https://loveczyu.github.io/Minecraft_Tsinghua_University/?lang=en#film) · [Furniture world](https://loveczyu.github.io/Minecraft_Tsinghua_University/download/Tsinghua-University-Furniture-1.21.1.zip) · [Standard world](https://loveczyu.github.io/Minecraft_Tsinghua_University/download/Tsinghua-University-Java-1.21.1.zip) · [Offline tour](https://github.com/LoveCZYu/Minecraft_Tsinghua_University/releases/latest/download/Tsinghua-Offline-Guide.zip) · [Lift mod](https://loveczyu.github.io/Minecraft_Tsinghua_University/download/Tsinghua-Lifts-1.1.1-fabric-1.21.1.jar)

Walk from the Old Gate to the Auditorium, take the passage from Yifu Library to the North Library or descend to the ice rink. The Shuimo campus includes 11 above-ground buildings, a G level and an LG teaching wing. A directory links 132 room numbers to their doors.

**Play in Java Edition 1.21.1.** Extract the `Tsinghua` folder into your instance’s `saves` directory. Keep `resources.zip` intact. Open the world in Singleplayer and right-click the guidebook. Press T and run `/function qinghua:guide` for a replacement book, `/function qinghua:rooms` for the room directory or `/function qinghua:lifts` for the lift directory.

**Furniture world.** Extract `Tsinghua_Furniture` into `saves`. Before opening it, install Fabric for 1.21.1 and [Fabric API](https://modrinth.com/mod/fabric-api/versions?g=1.21.1), [Another Furniture 4.0.2](https://modrinth.com/mod/another-furniture/version/8xUs6Teu) and [Macaw’s Furniture 3.4.1](https://modrinth.com/mod/macaws-furniture/version/x2pXgG0s). Restart the game, then choose **清华园 · 家具漫游**. Right-click a seat with an empty hand, press Shift to get up and right-click a curtain to move it. Missing mods can remove furnishings when you save. Use the separate standard download for vanilla play. [In-game views](https://loveczyu.github.io/Minecraft_Tsinghua_University/?lang=en#classes) · [364 classroom seat observations](docs/tour/audit/逐间座位实拍.csv)

**Teaching spaces.** Use [the walking map](https://loveczyu.github.io/Minecraft_Tsinghua_University/tour/walk.html) to get from the Old Gate to a door. Run `/function qinghua:classrooms` to browse 364 rooms across 22 buildings or wings. In Furniture, `/function qinghua:seats` takes you to the seat directory. We sat down and stood up at one seat in every listed teaching space. All have links to [university panoramas](docs/tour/audit/教室与实景.csv). Both worlds provide a walkable route to every listed classroom, with same-floor or lift alternatives for 340. These are game routes. Seat counts, decorations and door positions are estimates. The 31 teaching rooms at Ziqiang and Shunde use approximate in-game layouts within documented floors.

**Optional moving lifts.** With Java 21, Fabric Loader for 1.21.1 and [Fabric API](https://modrinth.com/mod/fabric-api/versions?g=1.21.1), place the lift JAR in your instance’s `mods` folder. Step onto the gold pad, pick a floor and wait for the doors to open. In vanilla, select a floor in chat for instant travel. [Each of the 135 lifts was ridden](docs/tour/audit/电梯实乘.csv) from the ground floor to one selected destination. All 854 landing positions were checked against saved block data.

**Explore without the game.** The [browser atlas](https://loveczyu.github.io/Minecraft_Tsinghua_University/tour/campus.html#v140) offers 164 panoramas. The [floor guide](https://loveczyu.github.io/Minecraft_Tsinghua_University/tour/routes.html) covers 541 destinations and 83 floor slices. Site navigation is bilingual, while most detailed labels and the in-game books use Chinese. The [80-second film](https://github.com/LoveCZYu/Minecraft_Tsinghua_University/releases/latest/download/Tsinghua-University-Film-1080p.mp4) combines in-game footage and independent world renders.

**Accuracy.** The horizontal scale is one metre per block. The 796 mapped footprints include 104 around the campus, plus wings, shelters and passages. For 645 regular footprints inside the main mapped boundary, the median intersection over union of projected structures and source outlines is 91.1%. This is an input-map comparison. The model is not a survey. Most doors, detailed interiors and 110 of the 135 lift locations are estimates or additions for play. The remaining 25 have varying levels of documentary support. See [alignment notes](ALIGNMENT.md), [installation](PLAY.md), [build instructions](BUILD.md) and [credits](CREDITS.md).

## Attribution

© [OpenStreetMap contributors](https://www.openstreetmap.org/copyright) · [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/) · [GlobalBuildingAtlas](https://github.com/zhu-xlab/GlobalBuildingAtlas) · CC BY-NC 4.0 · [Meta and WRI](https://registry.opendata.aws/dataforgood-fb-forestsv2/) · CC BY 4.0.

The original code uses the repository’s [MIT licence](LICENSE). Data, fonts and third-party materials retain their respective licences. The map is intended for non-commercial exploration. No Minecraft client, launcher, external mod or shader pack is included.

非官方校园复原项目，与清华大学、Mojang 和 Microsoft 无隶属关系。NOT AN OFFICIAL MINECRAFT PRODUCT. NOT APPROVED BY OR ASSOCIATED WITH MOJANG OR MICROSOFT.
