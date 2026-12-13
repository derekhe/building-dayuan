# 大源片区 · Blender 第三版

[打开大源工程](Gaoxin-Dayuan.blend)　·　[本地预览册](views/Dayuan/index.html)　·　[范围示意图](views/Dayuan/Scope.png)　·　[垂直俯视](views/Dayuan/Overhead.jpg)

本版是模拟飞行地景的建模检查稿。打开后按小键盘 0 查看默认相机。第 1 帧为白天，第 100 帧为夜景。F12 渲染当前机位。在大纲视图的 08 集合下展开 00，选择相机后按 Ctrl + 小键盘 0，即可切换到该相机。预览册可离线使用，保留同一目录中的图片即可。点击图片放大，用左右方向键切换。

## 这次细化了什么

| 集合 | 范围 | 重点和限制 |
|---|---|---|
| 01、02 | [朗诗熙华府](views/Dayuan/Langshi.jpg) | 天府二街北侧。17 栋住宅与一栋商业公寓分开建模，细化了[东南转角的竖排楼名](views/Dayuan/LangCorner.jpg)、浅色实墙、深灰窗带、阳台和内庭。部分连体轮廓已拆分，楼栋编号、层数和园林按可见资料估算。 |
| 03 | [世豪广场](views/Dayuan/Shihao.jpg) | 商场和蓝玻写字楼。东北角有 [SAIHO 立体字、曲面屏](views/Dayuan/Mall.jpg)，沿剑南大道有分组广告、玻璃入口和屋顶采光构件。广告图案为自绘示意。 |
| 04、05 | [伊藤洋华堂高新店](views/Dayuan/Ito.jpg) | 独立商场、鸽形灯箱、入口雨棚、外墙分缝、屋面设施，以及与世豪之间的广场和连廊。可对照[夜景](views/Dayuan/Plaza.jpg)。 |
| 06–09 | [大源中央公园](views/Dayuan/Park.jpg) | 湖岸、[半环木台](views/Dayuan/Pier.jpg)、[如意桥](views/Dayuan/Ruyi.jpg)、南侧绿道桥、[源野下沉庭院](views/Dayuan/Regular.jpg)、步道与近湖低层配套。另按航拍重建天府三街南侧的[四川省妇女儿童中心](views/Dayuan/South.jpg)。小径、植物、雕塑、庭院和裙楼曲线近似还原。 |
| 10、11 | 预览环境 | 路面、车流、灯具和 5,571 株共享网格的乔木实例。视口较慢时可先隐藏 11 集合内的乔木。 |
| 12 | 周边配景 | 雍湖湾靠公园一侧按低层院落、外圈按高层处理。凤凰城、桥北配楼和商场南侧街区调整了体量与部分立面，未逐栋精建。 |

既有的 07 集合保留[鹭洲里商业街、东北入口和鹭洲国际五栋住宅](Luzhouli.md)。其余远景主要沿用[高新南区底稿](README.md)。前两版文件独立保留。

## 作为地景使用

- 坐标沿用原 ZUUU 工程。基准空物体位于 WGS84 104.047°E、30.5515°N。子物体采用东、北、上，单位为米。跨工程合并时保留父级变换。
- 第三版替换了前版 74 个 OSM 建筑轮廓的对应模型，含周边校正。新增 61 个网格对象，约 90.4 万个三角面，含道路和配景，不含复用树木及保留的旧场景。详见[对象清单](data/Dayuan/index.json)和[重开检查](data/Dayuan/verified.json)。75 张在用的文件贴图均已打包。
- 当前地面为局部平面。源野和鹭洲里入口在预览地面设有开孔。地形高程、下沉空间、分级细节 LOD、默认建筑排除和模拟器夜景仍要在导出阶段处理。尚未生成或安装 MSFS 地景包。

## 参考依据

照片与视频用于比对体量、朝向和材质。场景不包含视频帧或照片贴图。

- 朗诗根据[项目介绍](https://www.landsea.cn/Group/DistributionDetails.aspx?fid=56&id=1825)、[楼栋与园林资料](https://www.sohu.com/a/514711054_557202)和[实拍视频](https://www.bilibili.com/video/BV17d4y1Z7V5/)核对。开头可见转角，约 00:43 和 01:05 可见山墙。
- 世豪参考[项目介绍](https://www.shine-town.com/aboutus/aboutus_yunying/id/13.html)、[正东侧航拍](https://www.bilibili.com/video/BV16bxq6uEqJ/)前 14 秒、[户外屏特写](https://www.bilibili.com/video/BV17qhJzmEME/)开头及[沿街实拍](https://www.bilibili.com/video/BV11hZLB8EjJ/)。
- 伊藤参考[高新店资料](https://www.iy-cn.cn/cd-iystore.html)及[四川在线现场照片](https://sichuan.scol.com.cn/ggxw/202108/58243794.html)。
- 公园参考[航拍一](https://sj.scpo.cn/detail/608378)、[航拍二](https://sj.scpo.cn/detail/522582)和[无人机视频](https://www.bilibili.com/video/BV16YWL6uEZE/)。约 00:11 可辨认湖心平台，00:20–00:27 可见如意桥北端和球场。其他参考包括[如意桥设计与实景](https://www.gooood.cn/ruyi-bridge-china-by-zzhk.htm)、[源野](https://www.onewedesign.cn/news/929.html)、[妇儿中心](https://sichuan.scol.com.cn/ggxw/202405/82538214.html)和[雍湖湾低层住宅资料](https://m.fang.com/xiaoqu/strategy/cd/3210895234.html)。
- 地图含 © OpenStreetMap contributors 数据。沿用项目内的 [Geofabrik 四川](https://download.geofabrik.de/asia/china/sichuan.html) 2026-12-11 数据，地图及派生数据遵循 [ODbL 1.0](https://www.openstreetmap.org/copyright)。

## 重建

以下命令在本仓库根目录运行。重建会更新第三版及同名预览。依赖前版 Gaoxin-Luzhouli.blend、data/blocks.json、data/Dayuan/osm.json、前版材质与源码，以及 Python、NumPy、Shapely 2.1、SciPy、Pillow、fonttools、pyproj、Windows 字体和 Blender 5.2。仅查看工程不需运行脚本。

```powershell
python Gaoxin/src/dayuan/surfaces.py
python Gaoxin/src/dayuan/build.py
python Gaoxin/src/dayuan/guide.py
& 'C:\Program Files\Blender Foundation\Blender 5.2\blender.exe' -b --factory-startup --python-exit-code 1 -P Gaoxin/src/dayuan/blend.py -- save Langshi Mall Ito Park Lake Shihao Plaza Ruyi South Flight LangCorner All ParkTop LangGarden WestBank RuyiDusk Regular Overhead Lights ParkEast LangLights Pier
python Gaoxin/src/dayuan/album.py
& 'C:\Program Files\Blender Foundation\Blender 5.2\blender.exe' -b --factory-startup Gaoxin/Gaoxin-Dayuan.blend --python-exit-code 1 -P Gaoxin/src/dayuan/inspect_model.py
```
