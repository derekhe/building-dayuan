# 鹭洲里与天府二街 · Blender 5.2

本次文件为 [Gaoxin-Luzhouli.blend](Gaoxin-Luzhouli.blend)，原 [Gaoxin-Draft.blend](Gaoxin-Draft.blend) 保留。已在 Blender 5.2.1 中重开工程，核对材质贴图、局部网格和活动相机。打开后按小键盘 0 切到街区鸟瞰，使用渲染视图或 F12 看灯光。第 1 帧为日景，第 100 帧为蓝调夜景。两帧是照明预设。

## 预览

[鹭洲里鸟瞰](views/Luzhouli/Aerial.jpg) · [入口](views/Luzhouli/Entry.jpg) · [天府二街夜景](views/Luzhouli/Dusk.jpg) · [水景与灯光](views/Luzhouli/Walk.jpg) · [沿街低空](views/Luzhouli/Street.jpg) · [内街](views/Luzhouli/Court.jpg) · [富华北路](views/Luzhouli/West.jpg) · [世豪与伊藤](views/Luzhouli/East.jpg) · [俯视](views/Luzhouli/Top.jpg)

## 范围与定位

- 场景保留高新南区底稿，在 07 建发鹭洲里集合下替换、拆分或细化了底稿中对应 65 个 OSM 轮廓的建筑。01–04 为商街、入口、住宅和周边，05–07 为预览道路、车辆与树木。00 为照明、相机和定位父级。
- 沿用 ZUUU 工程的米制坐标。街区基准空物体在大源坐标系内偏东 −631.5 m、偏北 184.8 m，等距方位投影反算约为 WGS84 104.04041988°E、30.55317168°N。父级转换及底稿数据来源详见 [README.md](README.md)。
- 对照总平面和实景重建商街外轮廓、内街、转角入口、绿墙、扶梯及下沉空间等可见特征。鹭洲国际 5 个主要住宅楼体采用 OSM 标注的 120 m，高度未实测。阳台层数、设备、绿植、部分商业立面、店名和周边高度为示意，未逐店核对现状。
- 属于飞行视角的地景美术工程。标高采用局部平地，尚未适配 MSFS 地形、夜间切换、LOD 和默认建筑排除。未生成或安装地景包。地面下方的商场入口利用预览地表开孔展示，进入模拟器前需独立处理。

## 重建

在本仓库根目录运行。依赖 Python、Shapely 2.1、numpy、Pillow、fonttools、pyproj、Windows 系统字体、Blender 5.2，以及第一版工程和 data/blocks.json。脚本仅生成细化版，不覆盖第一版。

```powershell
python Gaoxin/src/luzhouli/materials.py
python Gaoxin/src/luzhouli/build.py
& 'C:\Program Files\Blender Foundation\Blender 5.2\blender.exe' -b --factory-startup --python-exit-code 1 -P Gaoxin/src/luzhouli/blend.py -- save Aerial Entry Dusk Walk Street Court West East Top
```

## 参考

- © OpenStreetMap contributors，数据依 [ODbL 1.0](https://www.openstreetmap.org/copyright) 提供。四川 2026-12-11 地图数据与第一版共用。
- [建发房产项目介绍](https://www.cndrealty.com/trading.html) 和 [基准方中开放街区景观设计](https://www.sohu.com/a/207791734_687032)
- [总平面、效果图与实景图](https://award.kinpan.com/detail/index/2018070310565695299257cf31d9132)
- [四川在线 2021 年街区实景](https://sichuan.scol.com.cn/ggxw/202108/58243794.html) 和 [世豪广场项目介绍](https://www.shine-town.com/aboutus/aboutus_yunying/id/13.html)

参考照片未用作贴图。项目内的外墙、玻璃、招牌、灯光和地表材质均由脚本生成。
