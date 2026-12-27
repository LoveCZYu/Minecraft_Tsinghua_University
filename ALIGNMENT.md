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
- 411 处普通多层轮廓共 2,034 个模型楼层进行了连通检查。专项建筑另按区域计算 177 条步行路线。全图 132 个电梯位置、830 个停层检查了出梯后的同层可走区域。在 Fabric 客户端分别乘坐 132 处电梯，每处选定一个非首层目的地。记录选层界面、途中载具状态、实际到站高度和下客状态，详见[实乘表](docs/tour/audit/基础版电梯实乘.csv)。没有对 830 个停层的所有起终组合进行实机试乘。
- 468 条题字记录包括楼名、楼号、商户牌和施工围挡。独立渲染器逐字采样，从不同视角检查遮挡。字形、颜色、材料与安装位置仍含推估。没有名称的建筑不随意补造题名。

## English summary

The grid is centred at the Old Gate. One horizontal cell spans one metre. We compare a projection of the saved structures with source polygons, using a local azimuthal equidistant projection rotated by about 2.4°. Intersection over union measures the overlapping area divided by the combined area. The central campus median is 91.1% across 645 regular footprints. The Shuimo median is 89.0% across 11 footprints. The method includes roof overhangs and can group adjoining structures incorrectly.

Nine cases above still warrant particular attention. A further 307 have local differences, 444 are close to their reference outlines, 32 are open or overlapping structures, and four are marked as construction areas. These figures describe agreement with the input map. They do not establish ground accuracy or completeness. Entrance clearance and walk routes are checked against game geometry. Most fine detail remains estimated. See [attribution and limits](CREDITS.md).
