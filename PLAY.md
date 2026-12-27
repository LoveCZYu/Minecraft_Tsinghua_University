# 游览清华园 · Visit Tsinghua

[中文](#进入校园)　·　[English](#start-at-the-old-gate)

## 进入校园

1. 下载 [Java 版存档](https://github.com/LoveCZYu/Minecraft_Tsinghua_University/releases/latest/download/Tsinghua-University-Java-1.21.1.zip)，解压出 `Tsinghua`。把它放入所用 Java 1.21.1 实例的 `saves` 目录。已存在同名存档时，给新文件夹改名即可。
2. 检查文件夹内能直接看到 `level.dat` 和 `resources.zip`。后者保持压缩，提供题字、屋面、树枝、座椅和室内模型。
3. 进入单人世界 **清华园 · Tsinghua University**。首次进入从二校门出发。右键打开导览书，点击蓝色文字到达目的地。双击空格切换飞行。

### 建议路线

沿大草坪中轴向北到大礼堂，向西绕过工字厅去荷塘。再到西馆内院，穿过门厅转向北馆。想找水磨的具体房间时，可以先查[分层步行图](https://loveczyu.github.io/Minecraft_Tsinghua_University/tour/routes.html#qz/G347)，再领取房号簿。网站导览与资料表使用中文地名。

### 可选的升降模组

原版站在电梯的金色方块上，按 **T** 点层号传送。需要实际乘坐时，在独立的 **Java 1.21.1** 实例中使用 Java 21、Fabric Loader 和匹配的 [Fabric API](https://modrinth.com/mod/fabric-api/versions?g=1.21.1)。将 [Tsinghua Lifts](https://github.com/LoveCZYu/Minecraft_Tsinghua_University/releases/latest/download/Tsinghua-Lifts-1.0.0-fabric-1.21.1.jar) 和 Fabric API 的 JAR 放在实例的 `mods` 下，重启后进世界。

走入轿厢，在面板选择楼层。等门打开再离开。按 Esc 关掉面板后，走出去再回来就能重新选层。中途按潜行键会请求在就近层停靠。模组只对带本项目标识的地图工作。乘坐时它会暂时清空预设井道中间的一列方块，落客后恢复。请保留原始压缩包，避免在井道内施工。本项目按本地单人游戏设计。

### 常用命令

按 T 输入。下列命令对应本项目发布的地图。

| 地点 / Destination | 命令 / Command |
| --- | --- |
| 二校门 · Old Gate | `/function qinghua:home` |
| 导览书 · Campus guide | `/function qinghua:guide` |
| 全园地图 · Overview | `/function qinghua:overview` |
| 附近地图 · Local map | `/function qinghua:localmap` |
| 逸夫馆内院门 · Yifu Library | `/function qinghua:west` |
| 李文正馆 · North Library | `/function qinghua:north` |
| 求真书院 · Qiuzhen College | `/function qinghua:qz` |
| 厚德斋 · Houde Hall | `/function qinghua:houde` |
| LG 教学区 · Lower ground | `/function qinghua:lg` |
| 水磨房号簿 · Room directory | `/function qinghua:rooms` |
| G347 · 至正楼 | `/function qinghua:room/g347` |
| LG044 · 华罗庚 | `/function qinghua:room/lg044` |
| 澜园 · Lanyuan | `/function qinghua:lan` |
| 北体育馆 · North Gym | `/function qinghua:gym` |
| 北体冰场 · Ice rink | `/function qinghua:rink` |
| 电梯目录 · Lift directory | `/function qinghua:lifts` |
| 逸夫馆电梯 · Yifu lift | `/function qinghua:lift/yifu` |
| 至正楼电梯 · Zhizheng lift | `/function qinghua:lift/zhizheng` |
| 高斯区西梯 · Gauss West | `/function qinghua:lift/gauss_w` |

## Start at the Old Gate

Download the [Java world](https://github.com/LoveCZYu/Minecraft_Tsinghua_University/releases/latest/download/Tsinghua-University-Java-1.21.1.zip). Extract the `Tsinghua` folder into your Java 1.21.1 instance's `saves` directory. Rename the extracted folder if another world already uses the same name. The folder should contain `level.dat` directly. Leave `resources.zip` intact so the map can display custom lettering, roofs, furniture and trees.

Select **清华园 · Tsinghua University** in Singleplayer. Right-click the guidebook to travel, or press T and enter a command from the table above. Double-tap Space to fly. In-game location names and the detailed tour are primarily in Chinese.

Vanilla players can stand on a gold floor pad and click a floor in chat. For moving cabins, use Java 21 with Fabric Loader for Minecraft 1.21.1. Install [Fabric API](https://modrinth.com/mod/fabric-api/versions?g=1.21.1) and the [optional lift mod](https://github.com/LoveCZYu/Minecraft_Tsinghua_University/releases/latest/download/Tsinghua-Lifts-1.0.0-fabric-1.21.1.jar) in that instance's `mods` folder. Restart, enter a cabin, select a floor and wait for the doors to open. Step off and return if the panel was closed. Sneaking during a ride requests a stop at the nearest landing. The mod temporarily clears the central shaft column, then restores the original blocks. Keep shafts clear and retain a fresh copy of the world.

The map is an unofficial interpretation for single-player exploration. See [source notes](CREDITS.md) for data rights and the limits of the reconstruction.
