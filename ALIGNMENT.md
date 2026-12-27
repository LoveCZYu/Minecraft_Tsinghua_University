# 校园对齐记录 · Alignment report

## 比较范围

[按建筑查看轮廓、留影与入口](https://loveczyu.github.io/Minecraft_Tsinghua_University/tour/catalog.html) · [轮廓明细 CSV](docs/tour/audit/轮廓比对.csv) · [道路明细 CSV](docs/tour/audit/道路比对.csv)

地图原点是二校门的轮廓中心。源经纬度使用 WGS84，局部等距方位投影旋转约 2.4° 贴合校园主轴。X 向东、Z 向南，方格间距 1 米。校园格网里每个整数代表一个方格，玩家传送到格子中间时 X、Z 各加 0.5。

| 对照范围 | 轮廓数 | 常规对照数 | 中心间距中位数 | 投影交并比中位数 |
| --- | ---: | ---: | ---: | ---: |
| 主校园与五道口金融学院的地图地块 | 681 | 645 | 0.26 米 | 91.1% |
| 求真书院水磨园区 | 11 | 11 | 0.69 米 | 89.0% |
| 校外衔接街区 | 104 | 104 | 0.27 米 | 87.35% |

32 处连廊、看台、雨棚等开敞或叠合结构，另有 4 处施工范围，单独列在明细中。它们未进入常规对照的中位数。以上是模型与建模输入之间的差距。底图和其他参考本身的地理误差并未计入。

## 方法

1. [geo.py](engine/geo.py) 选取校界和周边街区的轮廓，在整数网格上截取边界与内院。两个重叠看台轮廓合并计数。每个索引对应一个源轮廓，连体楼、附翼和连廊都可能影响楼宇计数。
2. [reopen.py](engine/reopen.py) 从导出后的 Anvil 文件读取 21,760 个区块。比较使用实际保存的方块。文字和装饰展示实体不形成完整墙体。
3. [alignment.py](engine/alignment.py) 从地面以上第 3 格起提取结构投影，过滤树叶、部分枝干、护栏和小于 9 格的独立碎片。模型投影按最近的底图轮廓分配，最远取 10 米。更远的独立构件另列。此法难以区分相叠结构，也可能把接近建筑的装饰算入。
4. 交并比为模型投影和底图占格交集除以并集。中心间距比较模型占格中心与原始矢量多边形形心。底图内覆盖衡量多少原始占格有结构，无法反映超出的部分。参看每栋的轮廓叠合图，避免只读一个百分数。
5. 复查标记用于查找差异。底图内距模型超过 1.5 米的格子多于 8%，或模型距底图超过 1.5 米的格子多于 16%，或中心间距超过 3 米，或交并比低于 68%，都会标为重点复查。其余按局部差异分开。阈值是项目检查方法，不能充当测绘标准。
6. 校园与水磨共对照 926 段道路中心线。按米采样比对附近 1.5 米内的铺装，同时考虑局部土坡。附近铺装也可能是广场或台阶，不能当成精确路宽、连续通行或实测道路位置。

## 九处较大差异

| 编号 | 对象 | 交并比 | 解释或待核项 |
| ---: | --- | ---: | --- |
| 210 | 外围未标名长条建筑 | 73.2% | 邻近高架结构可能混入 |
| 224 | 清华天文台 | 63.8% | 圆顶、护栏与八角形基座叠合 |
| 227 | 未标名附屋 | 79.7% | 小面积建筑的外挑构件占比大 |
| 274 | 外围未标名轮廓 | 70.3% | 道路高架和建筑投影的分界待核 |
| 326 | 工字厅 | 62.3% | 这里只对照中央工字形，院墙与屋檐延伸到其他轮廓 |
| 328 | 工字厅南侧未标名门房 | 65.6% | 穿廊和院墙与相邻对象相接 |
| 367 | 中央主楼 | 82.3% | 柱廊、台阶和雨棚导致投影形心相差约 3.77 米 |
| 687 | 东南门岗亭 | 70.0% | 柱列和雨棚连接，地面开敞 |
| 750 | 外围未标名附楼 | 63.6% | 狭长屋顶的边缘对占格比例影响较大 |

表中的解释是对叠图的判断。另有 307 处含局部差异，444 处与底图接近。未用整体平移强行校正独栋偏差。地形为基础平面加局部坡地，真实标高、立面和绝大部分门位没有测量值。

## 位置和通行的证据

- 交叉参照校方校园图、公开卫星影像与地图点位。另参考 [ZhangyiLiu03 的清华园地图](https://github.com/ZhangyiLiu03/Tsinghua-Minecraft) 中的地点名称。按去括号、楼名简称等规则，290 个名称能直接匹配。作者地图中的 739 个不同传送位置包含楼前视角。未以传送点替代建筑中心，也未把双方共同使用的 OSM 数据当作独立的实测证据。
- [IvanZhang22 的三维校园](https://github.com/IvanZhang22/tsinghua-campus-3d) 明确区分官方示意图、历史轮廓与估计高度。2014 年的 [Tsinghua-Coordinates](https://github.com/lizy14/Tsinghua-Coordinates) 只用于历史对照。两份项目均未直接导入本地图。清华另有[校园实景数字三维模型捐赠报道](https://www.tsinghua.edu.cn/info/1731/70952.htm)，未取得该模型。
- 1,473 个已登记入口点中，1,449 个对应门扇，24 个是敞口。按可开启的门处理，检查门口、门内和门外紧邻一格的落脚面和两格净高。61 个入口参考图文或地图，1,412 个入口的具体位置含推定。同一个宽门可能有多个登记点。
- 411 处普通多层轮廓共 2,038 个模型楼层进行了连通检查。分层导览给出 541 个步行目的地，其中 364 处为教学空间。全图 135 个电梯位置、854 个停层检查了出梯后的同层可走区域。在 Fabric 客户端分别乘坐 135 处电梯，每处选定一个非首层目的地。记录选层界面、途中载具状态、实际到站高度和下客状态，详见[实乘表](docs/tour/audit/电梯实乘.csv)。没有对 854 个停层的所有起终组合进行实机试乘。
- 468 条题字记录包括楼名、楼号、商户牌和施工围挡。独立渲染器逐字采样，从不同视角检查遮挡。字形、颜色、材料与安装位置仍含推估。没有名称的建筑不随意补造题名。

## 教室、家具和室内路线

1. 清华[教室导览](https://vr.tsinghua.edu.cn/jsdl1.jhtml)中的 23 项公开浏览页覆盖 22 个楼馆或分区，三教一段和二段在本项目中合并展示。共收录 364 处教学空间。多数房间按示意图和室内实景拟合，舜德楼及自强科技楼 5 号楼的 31 间只有楼层与房间实景作为主要依据。东阶和西阶的内门按实景和空间估排。
2. 透视图会变形。游戏内的墙、门、课桌按方格摆放，座位容量不能由模型反推。阶梯教室用抬高的后排表示高差。非教学区和未取得图像的楼层仍含按用途布置的空间。楼内图以普通版存档重绘，家具版的部分桌椅及窗帘可交互。
3. 两份世界都从导出的区域文件读取。门扇按可打开处理，桌椅顶面不作为通路。364 处均有步行路径。69 处与楼门同层，271 处另有不走楼梯的电梯路径，24 处仅算出楼梯路径。4 个讲堂另设的开口也能从楼门到达。路径仅供游戏内游览。
4. 家具版包含 121,875 个椅子方块、19 个凳子、110,709 个桌子方块和 677 组两格高的窗帘。数量从导出的存档回读，包含外围和示意房间。教室内登记了 6,495 把椅子，其中 5,526 把紧邻从楼门可走到的空格。其余座椅可能需要隔着桌面交互，或在阶梯上就座。每间选一处，在带光影的独立客户端瞄准椅子、坐下、截图并起身。另抽查过图书馆、水磨、澜园、宿舍等区域，并操作了六教蓝帘。
5. [二校门出发的步行图](https://loveczyu.github.io/Minecraft_Tsinghua_University/tour/walk.html)按两个存档分别计算。从出生点 X 0、Y 64、Z 16 到 763 处有入口的轮廓共 1,473 个入口点均有路线。按四个水平方向逐格行走，允许半格高差和方向相符的楼梯。路线优先已铺路面，穿过室内和门的代价较高。步行米数包含台阶高差，用于游戏，不等于现实步行距离。算法未模拟人群和门扇开合的全过程。


[教学空间与实景](docs/tour/audit/教室与实景.csv) · [家具版可走路线](docs/tour/audit/家具版教室路线.csv) · [家具分布](docs/tour/audit/家具布置.csv) · [存档方块数](docs/tour/audit/模组方块.csv) · [逐间实坐记录](docs/tour/audit/逐间座位实拍.csv) · [其他区域抽查](docs/tour/audit/座椅实坐.csv)

## English summary

The grid is centred at the Old Gate. One horizontal cell spans one metre. We compare a projection of the saved structures with source polygons, using a local azimuthal equidistant projection rotated by about 2.4°. Intersection over union measures the overlapping area divided by the combined area. The central campus median is 91.1% across 645 regular footprints. The Shuimo median is 89.0% across 11 footprints. The method includes roof overhangs and can group adjoining structures incorrectly.

Nine cases above still warrant particular attention. A further 307 have local differences, 444 are close to their reference outlines, 32 are open or overlapping structures, and four are marked as construction areas. These figures describe agreement with the input map. They do not establish ground accuracy or completeness. Entrance clearance and walk routes are checked against game geometry. Most fine detail remains estimated. See [attribution and limits](CREDITS.md).

Both exports were read back from the region files. There are 364 classroom walks, including 271 with a lift alternative, 69 on the entry floor and 24 for which only a stair route was found. These are game routes. One aisle seat in each of the 364 teaching spaces was photographed in-game. The outdoor map covers 1,473 entrance points for 763 footprints. Both exports were checked for navigable routes from the Old Gate. Real classroom capacities and the location of every lift are unknown.
