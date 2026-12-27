# 资料、范围与署名 · Sources and attribution

## 比例和证据 / Scale and evidence

- 覆盖北京清华园、附属学校的部分区域、五道口金融学院、水磨园区与周边衔接地带。包含校外地物。用二校门作为局部坐标原点，采用 WGS84 局部等距方位投影，旋转约 2.4° 对齐校园主轴。水平每米对应一格，X 大体朝东，Z 大体朝南。地图矩形范围为 2,176 × 2,560 格。地面高度以统一标高为主，地形起伏为局部塑造。
- 覆盖率、投影交并比、中心间距衡量导出方块与输入轮廓之间的差异。轮廓受屋檐、雨棚、露台、连体建筑及取整影响。坐标和建筑未做实地测绘。工程、场地及室内用途可能已变。门、窗、屋顶、层高、分室、家具、树木的位置和样式都含推估。
- 图书馆和水磨按可取得的平面图、指路图与公开实景细化。水磨 LG 教学区图明确标作示意图，不能用于量距。G 层按局部资料布置，厚德斋图面写 G052，旁边图例从 G053 起，按房间图面保留 G052。六个 LG 电梯符号及至正楼的电梯有图示，其余停层需要推估。没有逐栋完整的电梯清单。
- 全部 135 处游戏井位中，22 处有图示或文字指路，3 处有楼内电梯的说明，110 处为游戏通行补设。单独列出每个井位的依据。即便有楼层图也只代表相对关系，不能证明井位尺寸、现实通行权限或全部停层。
- The horizontal grid uses one metre per block in a local azimuthal equidistant projection centred on the Old Gate. The axes follow the campus grid. Local terrain, storeys, interiors, doors and lettering are approximations. Roof overlap is measured against input polygons, not against surveyed reality. The guide documents estimates and unresolved features individually. Use these routes only inside the game.
- Of 135 in-game shafts, 22 follow plans or written directions and three have evidence for an elevator in that building. The other 110 are gameplay additions. Even the supported locations have approximate geometry and service levels.

## 地理数据 / Geodata

**© [OpenStreetMap contributors](https://www.openstreetmap.org/copyright)**. Map features and OpenStreetMap-derived databases are available under the [Open Database License 1.0](https://opendatacommons.org/licenses/odbl/1-0/). The campus extract was made from [Geofabrik Beijing](https://download.geofabrik.de/asia/china/beijing/index.html), with replication timestamp 2026-12-26 21:21:21 UTC. Coordinates are projected and clipped, some nonessential contact fields are omitted, and local identifiers have been added. The source extract and derived feature records are included in `data/campus.json` and `data/outlines.json`. Map data retains its own licence.

**GlobalBuildingAtlas**. Zhu, X. X., Chen, S., Zhang, F., Shi, Y. and Wang, Y. (2025). [GlobalBuildingAtlas](https://essd.copernicus.org/articles/17/6647/2025/), Earth System Science Data 17, 6647–6668. [GBA.LoD1 data](https://huggingface.co/datasets/zhu-xlab/GBA.LoD1) under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). The local height lookup is a subset matched by public feature identifiers and rounded. It guides approximate height and storey choices. Retain the attribution and the non-commercial restriction for this material and adaptations.

**Canopy height**. Meta and World Resources Institute, 2026, [Version 2 High Resolution Canopy Height Maps](https://registry.opendata.aws/dataforgood-fb-forestsv2/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Source imagery for CHM © 2016 Vantor. Accessed 27 December 2026. The height grid was cropped, resampled and projected locally. Canopy peaks were filtered against roads and buildings. The world also includes decorative planting.

卫星影像目视对照使用了 [Esri World Imagery](https://services.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer)，来源包括 Esri、Vantor、Earthstar Geographics 和 GIS User Community。影像可能早于在建项目，屋顶还会受拍摄角度影响。公开文件不分发影像切片。公开的百度、高德与 Google 地图页面没有提供本项目可核实的全校逐栋测量数据。

## 校方图文与指路资料 / University references

- [校方校园地图](https://www.tsinghua.edu.cn/zjqh/xyfg/xydt.htm) · [校园建筑与景观](https://www.tsinghua.edu.cn/zjqh/xyfg/xyjg.htm) · [二校门](https://www.tsinghua.edu.cn/en/info/1245/9358.htm) · [大礼堂](https://www.hall.tsinghua.edu.cn/column/cdzl_dlt) · [第六教学楼](https://www.tsinghua.edu.cn/info/1360/1410.htm)
- [逸夫馆楼层图](https://lib.tsinghua.edu.cn/en/Space1/Space_Layout/Main_Library_West_Section__YiFu_Library_.htm) · [北馆楼层图](https://lib.tsinghua.edu.cn/en/Space1/Space_Layout/Main_Library_North_Section__Mochtar_Riady_Librar.htm) · [馆舍风貌 / 西馆](https://lib.tsinghua.edu.cn/gk/gsfm/xg.htm) · [北馆](https://lib.tsinghua.edu.cn/gk/gsfm/bg.htm) · [老馆](https://lib.tsinghua.edu.cn/gk/gsfm/lg.htm)
- [求真书院](https://qzc.tsinghua.edu.cn/en/info/1126/4932.htm) · [水磨园区相关报道](https://www.tsinghua.edu.cn/info/1177/125741.htm) · [水磨建设资料](https://ggzyfw.beijing.gov.cn/jyxxgcjszbjh/20231103/4252738.html)。参考了提供给本项目的书院地图指引、楼梯照片、厚德斋房号图、G347 路线及 LG 分区图。公开版只包含为游戏重新表达的房号和近似空间关系，未附原始校内文件、照片和分享链接。
- [学生食堂](https://www.tsinghua.edu.cn/ysfwzx/info/1004/1007.htm) · [教工食堂](https://www.tsinghua.edu.cn/ysfwzx/info/1004/1008.htm) · [餐饮资料](https://www.tsinghua.edu.cn/ysfwzx/info/1004/1009.htm) · [校园生活手册](https://www.is.tsinghua.edu.cn/CampusLife.pdf)
- [北体育馆](https://www.tsinghua.edu.cn/info/2965/105213.htm) · [场馆报道](https://www.tsinghua.edu.cn/info/1183/103258.htm) · [附中游泳馆工程](https://qhfz.edu.cn/info/1061/21348.htm) · [科学博物馆工程](https://tsm.tsinghua.edu.cn/?page_id=2)
- [凯风楼东南门的乘梯指引](https://www.zhongwen.tsinghua.edu.cn/info/1126/1112.htm) · [艺术博物馆电梯维保](https://www.artmuseum.tsinghua.edu.cn/news/dtxw/202512/t20251230_20474.shtml) · [李兆基楼仪器指路](https://yqgx.tsinghua.edu.cn/webSite/websiteAction.do?ms=goDevelopEquip&pagenum=1&searchfor=&sysid=0&tagname=EDS)
- [主校门石柱](https://www.tsinghua.edu.cn/info/1365/81268.htm) · [天文台](https://www.tsinghua.org.cn/info/1952/16754.htm) · [紫荆公寓区](https://www.tsinghua.edu.cn/info/1360/1399.htm) · [学生活动中心设计资料](https://ghzrzyw.beijing.gov.cn/zhengwuxinxi/gzdt/sj/202410/P020241029375586026699.pdf)

## 教室全景和家具 / Classrooms and furniture

清华大学[教室导览](https://vr.tsinghua.edu.cn/jsdl1.jhtml)提供虚拟漫游、房号与部分楼层示意图。校方照片、图纸和播放器保留在原站，本项目提供直达链接并使用独立绘制的方块与模型。公开展示中的房间位置和桌椅数量不能用作场地预约或现场指路。自强科技楼以[校方教室检查报道](https://www.tsinghua.edu.cn/info/1177/121210.htm)和[中庭及教室介绍](https://www.peopleapp.com/rmharticle/30050964164)辅助判断。舜德楼参看[学院楼馆沿革](https://yuanqing.sem.tsinghua.edu.cn/sem30/info/1033/1310.htm)。

Room numbers and photographic references are linked to the university's own viewer. Site photos and floor plans remain with their publishers. The room envelopes, furnishing arrangements and teaching equipment in the game are independent interpretations.

- [第六教学楼C座](https://vr.tsinghua.edu.cn/jsdl1/1166.jhtml)
- [第三教学楼二段](https://vr.tsinghua.edu.cn/jsdl1/1165.jhtml)
- [第六教学楼B座](https://vr.tsinghua.edu.cn/jsdl1/1164.jhtml)
- [第三教学楼三段](https://vr.tsinghua.edu.cn/jsdl1/1163.jhtml)
- [第三教学楼一段](https://vr.tsinghua.edu.cn/jsdl1/1162.jhtml)
- [自强楼](https://vr.tsinghua.edu.cn/jsdl1/1161.jhtml)
- [第五教学楼](https://vr.tsinghua.edu.cn/jsdl1/1157.jhtml)
- [第六教学楼A座](https://vr.tsinghua.edu.cn/jsdl1/1137.jhtml)
- [建华楼](https://vr.tsinghua.edu.cn/jsdl1/1136.jhtml)
- [舜德楼](https://vr.tsinghua.edu.cn/jsdl1/1133.jhtml)
- [逸夫技术科学楼](https://vr.tsinghua.edu.cn/jsdl1/1127.jhtml)
- [明理楼](https://vr.tsinghua.edu.cn/jsdl1/1126.jhtml)
- [新水利馆](https://vr.tsinghua.edu.cn/jsdl1/1125.jhtml)
- [旧水利馆](https://vr.tsinghua.edu.cn/jsdl1/1124.jhtml)
- [旧经管报告厅](https://vr.tsinghua.edu.cn/jsdl1/1123.jhtml)
- [第一教学楼](https://vr.tsinghua.edu.cn/jsdl1/1122.jhtml)
- [东阶梯教室](https://vr.tsinghua.edu.cn/jsdl1/1121.jhtml)
- [建筑馆报告厅](https://vr.tsinghua.edu.cn/jsdl1/1120.jhtml)
- [西阶梯教室](https://vr.tsinghua.edu.cn/jsdl1/1119.jhtml)
- [第四教学楼](https://vr.tsinghua.edu.cn/jsdl1/1118.jhtml)
- [清华学堂](https://vr.tsinghua.edu.cn/jsdl1/1117.jhtml)
- [法律图书馆地下一层](https://vr.tsinghua.edu.cn/jsdl1/1116.jhtml)
- [第二教学楼](https://vr.tsinghua.edu.cn/jsdl1/1115.jhtml)

家具漫游使用 [Fabric API](https://modrinth.com/mod/fabric-api/versions?g=1.21.1)、[Another Furniture 4.0.2](https://modrinth.com/mod/another-furniture/version/8xUs6Teu) 和 [Macaw’s Furniture 3.4.1](https://modrinth.com/mod/macaws-furniture/version/x2pXgG0s)。模组文件和模组原始美术资源不随本项目再发布。项目包含方块标识和仅对本存档生效的自绘教室模型。学校家具实景与游戏画面相互独立。

Furniture uses [Fabric API](https://modrinth.com/mod/fabric-api/versions?g=1.21.1), [Another Furniture 4.0.2](https://modrinth.com/mod/another-furniture/version/8xUs6Teu) and [Macaw’s Furniture 3.4.1](https://modrinth.com/mod/macaws-furniture/version/x2pXgG0s). Download the mods from their authors. Both saves include original campus models and use the game’s installed resources. The classroom gallery was captured in the Fabric world with Complementary Unbound.

## 相关工作 / Related work

- [ZhangyiLiu03 / Tsinghua-Minecraft](https://github.com/ZhangyiLiu03/Tsinghua-Minecraft). Compared place names and visitor viewpoints to flag differences. Its teleport targets are observation positions. No world, mod or textures from this project are bundled here.
- [IvanZhang22 / tsinghua-campus-3d](https://github.com/IvanZhang22/tsinghua-campus-3d) and its [source notes](https://github.com/IvanZhang22/tsinghua-campus-3d/blob/main/docs/v1.1-数据依据.md). Consulted for location sources and coverage limitations.
- [lizy14 / Tsinghua-Coordinates](https://github.com/lizy14/Tsinghua-Coordinates), historical location cross-check. [THUnion / 二校门](https://www.bilibili.com/video/BV1BE411x7Ze/), an earlier student recreation.
- The project presentation draws on the teaser and topic-based organization of [RoboCoach](https://robocoach-ai.github.io/). Its code, images and identity are not included.

## 代码、字体和画面 / Code, fonts and footage

本仓库原有 MIT 许可证适用于本项目的原创代码。第三方数据和字体另按各自许可使用。存档与画面以非商业展示和游览为目的。The [MIT licence](LICENSE) covers original project code. Separate data and font terms remain in effect.

Fonts for the original lettering are [Ma Shan Zheng](https://github.com/google/fonts/tree/main/ofl/mashanzheng), [ZCOOL XiaoWei](https://github.com/google/fonts/tree/main/ofl/zcoolxiaowei) and [LXGW WenKai](https://github.com/lxgw/LxgwWenKai). Their SIL Open Font Licenses are in `data/fonts` and the embedded resource pack. Lettering approximates visual character, without reproducing exact handwriting.

Game footage was captured locally in a copy of the campus using Minecraft Java Edition with [Fabric](https://fabricmc.net/), [Iris](https://modrinth.com/mod/iris), [Sodium](https://modrinth.com/mod/sodium) and [Complementary Unbound](https://modrinth.com/shader/complementary-unbound). Wide views and some scenes use an independent voxel renderer. Original instrumental soundtrack generated for this film with OpenAI Sound. No game client, launcher, account data, third-party mod or shader is redistributed.

非官方个人作品，未获清华大学、Mojang 或 Microsoft 认可或赞助。NOT AN OFFICIAL MINECRAFT PRODUCT. NOT APPROVED BY OR ASSOCIATED WITH MOJANG OR MICROSOFT. This project is independent of Tsinghua University. See [Minecraft Usage Guidelines](https://www.minecraft.net/en-us/usage-guidelines).
