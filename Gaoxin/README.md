# 成都高新南区 · 大源  |  Blender 5.2 第一版粗稿

打开 Gaoxin-Draft.blend。默认相机从大源中央公园西侧向东。小键盘 0 切换相机视角，views 文件夹有 4 张预览。预览场地约 6.4 × 8.32 km，覆盖高新南区部分区域及相邻街区，未按行政边界裁剪。未包含高新西区。

定位使用与上级 ZUUU.blend 相同的 WGS84 等距方位投影和跑道方向，米制。投影中心为 103.95°E、30.57°N，Y 轴相对真北顺时针旋转 21.92801228°。基准空物体位于大源 104.047°E、30.5515°N，其子物体使用东、北、上局部坐标。跨工程合并需保留父级变换。全场暂取平地，未适配模拟器地形、默认建筑排除或 LOD，未打包。

6,731 个楼体对象保留 OSM way 编号与 Height source 属性，另建环球中心。145 个读取了高度，1,878 个按楼层换算，4,708 个按用途和区域估计或按参考调整。仅取闭合建筑轮廓，可能存在缺楼、裙楼重叠、内院填实或楼高偏差。道路和树木用作预览，位于 90 集合。外墙贴图按类型生成，未对照单栋窗格。照片仅用于观察体量。

## 数据和来源

© OpenStreetMap contributors，地图数据及其派生数据 blocks.json 依 ODbL 1.0 提供。底图 ground.png 根据相同数据绘制。Geofabrik 四川 2026-12-11。重建时从 ZUUU 目录依次运行 work/env/Scripts/python.exe Gaoxin/src/extract.py、python Gaoxin/src/prepare.py 和 Blender 5.2 --background --factory-startup -P Gaoxin/src/city.py -- render。需要 osmium、shapely 2.1、numpy、pyproj 和 Pillow。

- https://www.openstreetmap.org/copyright
- https://opendatacommons.org/licenses/odbl/1-0/
- https://download.geofabrik.de/asia/china/sichuan.html
- 大源 https://sj.scpo.cn/detail/522579 和 https://sj.scpo.cn/detail/608376
- 金融城 https://sj.scpo.cn/detail/529534
- 环球中心 https://sj.scpo.cn/detail/522611 和 https://sj.scpo.cn/detail/522245
