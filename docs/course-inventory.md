# Blender 2.5D 课程索引

本地 B471 英语原版共 **7 章、47 个独立课节**，总时长约 **6 小时 3 分**。课号以原版文件名为准，每节只计一次。笔刷安装短片和曲线转网格预览列在对应的配套资料中。

## 按想改善的画面选课

想按画面挑选效果，可以直接打开[第二版候选清单与预览](effect-candidates/preview-v2.md)，也可以对照[第一版清单与预览](effect-candidates/README.md)。

| 项目里的视觉需求 | 先看哪段英语原片 | 可对照的练习或演示工程 |
|---|---|---|
| 给风景画上手绘笔触 | `21.mp4` 讲纹理绘制，`22.mp4` 讲外部覆绘。`23.mp4` 的 22:58 和 34:27 可对照材质与完成画面 | 第三章笔刷和安装短片 |
| 让岩石等道具呈现不同的明暗分界，或改变器皿轮廓的粗细 | `25.mp4` 对照不同材质球。`40.mp4` 的 00:16 展示锅和水壶的外缘，01:45–02:15 查看沿法线的位移与噪声 | 材质球打开 `Shaders_style_2.blend`。描边打开 `outline_demo (2).blend` |
| 让分层插画产生镜头纵深 | `15.mp4` 讲分层，`16.mp4` 移动相机。`20.mp4` 的 00:14 起介绍固定镜头投影 | 第二章的独立工程待核实，可直接对照原片 |
| 让花草沿路径生长或铺满地面 | `39.mp4` 沿曲线生成，`41.mp4` 散布草与花。`37.mp4` 的 41:40 展示植被场景 | `Curve_to_mesh.blend` 和曲线预览短片、`Scatering.blend` |
| 做出动态水面、火苗、云层或纸片消散 | 水面看 `26.mp4`，火焰看 `27.mp4`、`28.mp4`，云层看 `29.mp4`、`31.mp4`，纸片烧蚀看 `42.mp4` | 水、火、云与 Burn 工程可在下表按课号查找 |
| 让动作有重量感或保留手绘线条 | `9.mp4`、`10.mp4` 演示弹跳与挤压拉伸，`35.mp4`、`36.mp4` 分别讲笔画动画和转网格 | 第一章三份弹跳球练习、`stikman.blend`、`GP_Mesh.blend` |
| 给动画加运动模糊，或把渲染序列剪成竖屏成片 | `45.mp4` 看合成，`46.mp4` 讲运动模糊。`47.mp4` 的 00:23 导入序列，03:36 展示竖屏剪辑 | 第七章的独立工程待核实，可直接对照原片 |

[逐课对照](#逐课对照) · [配套练习与演示工程的本地路径](#配套练习与演示工程) · [额外素材包](#额外素材包)

## 如何定位同一节课

在本地打开课程目录 `B471 【中文配音及原版】2026 Blender2D&3D超级风格化/`。下表的原片文件名均相对于此目录。课号、章节顺序、时长及逐课对照中的片内时间点均以 B471 英语原版为准。

| 版本 | 文件位置 | 用途 |
|---|---|---|
| 英语原版 | 根目录的 `1.mp4` 至 `47.mp4` | 英文笔记的提取来源。按下表打开原片后在播放器中跳转到片内时间。 |
| 朗读版（AI 翻译版） | `朗读/` 下的同名文件，例如第 25 节为 `朗读/25.mp4` | 同一独立课节的译配。朗读与原片时间轴可能不同。 |

此前清点的「大师班」为前十节的重复副本，其 10 个视频及 30 份独立字幕已从当前工作树清理。旧版比对记录见[课程清点 #2](https://github.com/XYBuilds/3d-to-2d/issues/2#issuecomment-7340722035)。

**第 37 节请使用根目录原版。** 原版 45:06.57，朗读版 38:11.97。两版在 38:10 仍显示相同的植被和节点界面。原版随后调整草叶、散布高茎植物、布置四朵花；44:45 显示存档，45:06 仍在调整相机。朗读版少了约 6:55。详见[第 37 节英文笔记](lessons/37/README.md)。同号匹配以课节为单位，其余各对也只做了抽帧核对，未逐帧或逐句校对。

## 逐课对照

点击原片文件名可打开对应的英文笔记，再按笔记中的时间定位到演示片段。

英文名取自片头，中文名概括实际内容。第 37 节采用画面描述。时长四舍五入至秒。讲解和另录的完整操作演示各占一行，便于按需回查。第 22 节标作额外章节，也收录在编号主课中。

### 第一章 · 基础与动画

| 英语原片 | 时长 | 学习内容 | 片头或原片定位 |
|---|---:|---|---|
| [1.mp4](lessons/01/README.md) | 4:24 | 下载与配置 Blender | Download and Setup |
| [2.mp4](lessons/02/README.md) | 3:37 | 顶部菜单 | Top bar |
| [3.mp4](lessons/03/README.md) | 4:52 | 视图导航 | Navigation |
| [4.mp4](lessons/04/README.md) | 2:18 | 启用扩展 | Addons |
| [5.mp4](lessons/05/README.md) | 3:00 | 工作区 | Workspaces |
| [6.mp4](lessons/06/README.md) | 10:31 | 属性面板与渲染设置 | Properties |
| [7.mp4](lessons/07/README.md) | 5:29 | 常用工具与快捷键 | Tools |
| [8.mp4](lessons/08/README.md) | 11:45 | 时间线与动画工具 | Animation tools |
| [9.mp4](lessons/09/README.md) | 5:18 | 动画原理 | Animation Principles。05:00 起讲带尾小球和手部运动弧线练习 |
| [10.mp4](lessons/10/README.md) | 8:59 | 弹跳球演示 | Animation Principles (demo)。00:00 对照向前弹跳和多层台阶，06:37 起展示结果 |

### 第二章 · 制作流程与镜头

| 英语原片 | 时长 | 学习内容 | 片头或原片定位 |
|---|---:|---|---|
| [11.mp4](lessons/11/README.md) | 3:27 | 制作流程 | Pipelines。草图、分层、投影与最终输出 |
| [12.mp4](lessons/12/README.md) | 8:17 | 多边形建模 | Modeling |
| [13.mp4](lessons/13/README.md) | 7:33 | 车辆建模演示 | Modeling (demo)。用侧面参考图建立车体 |
| [14.mp4](lessons/14/README.md) | 4:15 | 资产浏览器与模型导入导出 | Asset Browser |
| [15.mp4](lessons/15/README.md) | 6:46 | 分层插画制作流程 | Simple PipeLine |
| [16.mp4](lessons/16/README.md) | 2:07 | 相机动画 | Camera animation。在分层风景中移动镜头 |

### 第三章 · 材质、投影与手绘

| 英语原片 | 时长 | 学习内容 | 片头或原片定位 |
|---|---:|---|---|
| [17.mp4](lessons/17/README.md) | 6:46 | 着色器编辑器 | Shading |
| [18.mp4](lessons/18/README.md) | 6:08 | UV 展开与编辑 | UV editing |
| [19.mp4](lessons/19/README.md) | 3:14 | 场景灯光 | LIGHT |
| [20.mp4](lessons/20/README.md) | 4:45 | 相机投影贴图 | Projection。00:14 出现定镜头、渲染、覆绘、投影的步骤图 |
| [21.mp4](lessons/21/README.md) | 11:39 | 纹理绘制 | Texture Paint。对照 Blender 和 Photoshop 的绘制工具 |
| [22.mp4](lessons/22/README.md) | 1:20 | 外部编辑器覆绘 | QUICK EDIT。片头标记 Extra Chapters |
| [23.mp4](lessons/23/README.md) | 37:03 | 风景建模与手绘演示 | Demo Modeling and Hand Paint。03:42 山形，22:58 纹理和材质，34:27 彩色风景 |

### 第四章 · 程序化材质与特效

[按制作目标查找方法与配套演示工程（英文）](lessons/procedural-materials-and-effects.md)

| 英语原片 | 时长 | 学习内容 | 片头或原片定位 |
|---|---:|---|---|
| [24.mp4](lessons/24/README.md) | 4:57 | 程序化着色与特效导论 | INTRO。开场列出卡通材质、水、火与云 |
| [25.mp4](lessons/25/README.md) | 1:42 | 风格化着色器示例 | Style shaders |
| [26.mp4](lessons/26/README.md) | 7:40 | 水材质 | WATER |
| [27.mp4](lessons/27/README.md) | 4:56 | 着色器火焰 | FIRE。03:03 展示球面火焰 |
| [28.mp4](lessons/28/README.md) | 7:20 | 火苗造型与动画 | Flame。00:44 重塑球体，06:49 画面显示分层火苗 |
| [29.mp4](lessons/29/README.md) | 2:17 | 云的制作方法 | CLOUDS |
| [30.mp4](lessons/30/README.md) | 8:37 | 粒子系统与草地 | Particles。02:45 粒子和扰动，08:00 草丛交互 |
| [31.mp4](lessons/31/README.md) | 4:28 | 体积效果 | Volumetric。00:26 用 Suzanne 演示体积，后段回到风景 |
| [32.mp4](lessons/32/README.md) | 5:43 | 布料模拟与绑定 | Simulation and RIG。以旗帜或布料起步 |

### 第五章 · Grease Pencil

| 英语原片 | 时长 | 学习内容 | 片头或原片定位 |
|---|---:|---|---|
| [33.mp4](lessons/33/README.md) | 17:38 | Grease Pencil 入门 | Grease Pencil Intro |
| [34.mp4](lessons/34/README.md) | 4:46 | Grease Pencil 笔刷与材质 | Brushes |
| [35.mp4](lessons/35/README.md) | 9:01 | Grease Pencil 动画 | GP Animation |
| [36.mp4](lessons/36/README.md) | 13:43 | Grease Pencil 转网格 | GP to MESH |
| [37.mp4](lessons/37/README.md) | 45:07 | 花朵绘制、建模与植被场景演示 | 画面描述名。04:30 花瓣轮廓，14:26 花瓣上色，27:58 整花，41:40 植被场景，45:06 相机构图 |

### 第六章 · 几何节点

[按制作目标查找节点、输入和演示工程（英文）](lessons/geometry-nodes.md)。第 38 节结尾展示程序化眼睛，主要操作是按索引和高度选择几何、为刺猬制作尖刺和材质。

| 英语原片 | 时长 | 学习内容 | 片头或原片定位 |
|---|---:|---|---|
| [38.mp4](lessons/38/README.md) | 12:30 | 几何节点入门 | Geometry nodes Intro |
| [39.mp4](lessons/39/README.md) | 10:17 | 曲线转网格 | Curve to Mesh。沿曲线生成几何和分布实例 |
| [40.mp4](lessons/40/README.md) | 4:23 | 自定义描边 | Custom Outline。00:16 锅与水壶外缘，01:45–02:15 沿法线位移与噪声 |
| [41.mp4](lessons/41/README.md) | 7:13 | 几何节点散布与粒子 | Particles。00:14 已切入草地散布，与第 30 节分别学习 |
| [42.mp4](lessons/42/README.md) | 6:51 | 燃烧消散 | Burn。以纸片烧蚀、消失为例 |

### 第七章 · 渲染与后期

| 英语原片 | 时长 | 学习内容 | 片头或原片定位 |
|---|---:|---|---|
| [43.mp4](lessons/43/README.md) | 2:46 | 常见故障 | BUGS |
| [44.mp4](lessons/44/README.md) | 3:55 | 场景渲染 | Render |
| [45.mp4](lessons/45/README.md) | 8:01 | 合成 | COMPOSITING。演示 Eevee 与实时合成 |
| [46.mp4](lessons/46/README.md) | 1:43 | 运动模糊与后期效果 | Motion Blur。片头亦提到景深和色彩管理 |
| [47.mp4](lessons/47/README.md) | 3:53 | 渲染序列剪辑与输出 | CAPCUT。00:23 导入序列，03:36 竖屏剪辑 |

## 配套练习与演示工程

以下路径相对于 B471 的 `配套素材/素材/`。第一章弹跳球是配套练习。其余文件按用途列出，包括演示工程、笔刷、参考文档及效果预览。已用 Blender 读取全部 **21 个独立存放的 .blend 文件**的场景、对象、材质或节点组名称，以便按课找到练习。工程对应关系依据文件夹、数据块与画面，尚未逐项复现渲染。

| 对应课节 | 位置与文件 | 归属证据与使用方式 |
|---|---|---|
| 9–10 | `Chapter 1 Base/Home_work/1_squash_Stretch_bouncing_ball_straight.blend`<br>`Chapter 1 Base/Home_work/1_squash_Stretch_bouncing_ball_go.blend`<br>`Chapter 1 Base/Home_work/1_squash_Stretch_bouncing_ball_different.blend` | 三份配套练习依次为原地弹跳、前进弹跳和多层台阶弹跳。前两份含 `ball_rig` 与挤压控制器，第三份含球体和一组台阶立方体。第 10 节开场直接对照后两种。第 9 节末另提带尾球和手的弧线，未找到同名专用工程。 |
| 21、23 | `Chapter 3 Shaders/Brushes/brushes4_3.blend`<br>`Chapter 3 Shaders/Brushes/How to instal brushes_压制.mp4` | 同目录短片约 26 秒，00:08 打开首选项，00:16 设置文件路径，00:24 可见笔刷。文件包含笔刷、GPencil 对象，供纹理绘制和手绘使用。 |
| 24、25 | `Chapter 4 VFX/Files/Shaders_style_2.blend` | 第 24 节 01:20 的材质库与第 25 节的工程名相同。含多个编号材质球、玻璃与树叶材质，对应风格化材质展示。 |
| 26 | `Chapter 4 VFX/Files/Water_beginer.blend` | 00:25 标题栏与此文件名相同。工程含平面、球体与 `water.002`。03:50 已切到 `water.blend`，本地未核实该进阶工程。 |
| 27、28 | `Chapter 4 VFX/Files/Fire.blend`<br>`Chapter 4 VFX/Files/flame_deno.blend` | 第 27 节 03:01 标题栏为 `Fire.blend`，配套工程含 `Flame Driver` 与多组火焰对象。第 28 节 02:17 标题栏为 `flame_deno.blend`，配套工程有 Sphere、Empty 和内嵌的火苗贴图 `flame`。 |
| 29、31 | `Chapter 4 VFX/Files/Cloud_fx.blend`<br>`Chapter 4 VFX/Cloud Generators/ProceduralCloudscapev0.2.blend`<br>`Chapter 4 VFX/Cloud Generators/Cloud Generators.docx` | 第 29 节 01:20 标题栏为 `Cloud_fx.blend`，配套工程含 `Cloud_anime` 与内嵌的 `cloud_texture.png`。生成器含 `ProceduralCloudscape_v0.2` 与 `Mist` 节点组。文档给出免费与付费云工具参考。第 31 节另以 Suzanne 转体积，后段在 `Village_road.blend` 加入雾。 |
| 30 | `Chapter 4 VFX/Files/Grass.blend` | 03:39 和 08:00 标题栏为 `Grass.blend`，配套工程含 `Grass_1`、`Grass_2` 两组毛发和带碰撞的球体。第 41 节另有几何节点工程。 |
| 24 | `Chapter 4 VFX/Files/Monkey'.blend` | 第 24 节 01:58 和 04:25 标题栏均有此文件名（含撇号）。配套工程含有 Solidify 和 Subdivision 的 Suzanne、线稿材质与内嵌 `tree_texture.psd`。片中另建了练习用的第二个头。 |
| 34 | `Chapter 5 Grease Pencil/2 Brush/brushes4_3.blend`<br>`Chapter 5 Grease Pencil/2 Brush/brushes5_0_1.blend` | 两份均有 `GP_BRUSH_01` 等材质。第五章与第三章的同名文件大小、对象与材质清单不同，回查时保留所在章节。两份第五章笔刷的版本差异未验证。 |
| 35 | `Chapter 5 Grease Pencil/3 GP_Animation/stikman.blend` | 含多个 GPencil 对象、笔画动作及相机动作。 |
| 36、37 | `Chapter 5 Grease Pencil/4 GP_TO_MESH/GP_Mesh.blend` | 第 36 节 01:12、11:10 和第 37 节 01:10、26:40、44:40 的窗口标题均为 `GP_Mesh.blend`。配套工程含植物树干、花苞节点组和笔刷材质。第 37 节重新演示制作过程。两节录像与配套文件是否为同一保存版本仍待核实。 |
| 38 | `Chapter 6/1_Intro/Procedural_eyes.blend` | 第 38 节 12:07 标题栏显示此文件名，12:26 展示带眼睛的刺猬。工程内 Cube.001 的节点组通过同一选区控制位移和材质。 |
| 39 | `Chapter 6/2 Curve_toMesh/Curve_to_mesh.blend`<br>`Chapter 6/2 Curve_toMesh/Curve_to_mesh_demo_压制.mp4` | 工程内有 Bézier 曲线、树叶和 `Lians_1` 等节点组。约 8 秒的配套短片从花草间穿过，供对照效果；主课约 10:17，含节点操作。 |
| 40 | `Chapter 6/3 Outline/outline_demo (2).blend` | 含 Suzanne、`lineart` 材质与几何节点组。 |
| 38、41 | `Chapter 6/4 Particles/Scatering.blend` | 第 38 节 00:45 与第 41 节 06:45 的标题栏显示同一路径。前者展示网格数据，后者讲解草地散布。配套工程含 `Grass`、`Flowers` 和 `WIND` 节点组。确切保存版本待核实。 |
| 42 | `Chapter 6/5 Burn/paper_burn_final_demo.blend` | 含几何节点、位移节点组与动画动作，所在目录和文件名与纸片烧蚀演示对应。 |

第二章、第七章未见对应的独立工程目录。第 13 节的车辆建模、第 23 节的手绘风景均有完整编号视频，专属源工程未确认。可用视频内操作和画面回查。

## 额外素材包

B471 的 `配套素材/超好用！2026最新版✎☍Blender细腻的风格化插件，资产集合/` 单列 14 项。核查了目录和 ZIP 成员名称，未验证安装、兼容性及外部下载可用性。未找到讲师将这些具体商品包列为必修的依据；第 29 节随附文档确有 RealCloud 的付费参考，但本地同类额外项仅有 TXT。

| 额外目录号 | 名称 | 本地可见内容 |
|---:|---|---|
| 1 | Real Water | 1 个 ZIP，含说明及内层压缩包 |
| 2 | Real Cloud Generator | 仅 TXT |
| 3 | Forest V2 Generator | 仅 TXT |
| 4 | Stylized Animated Grass / Grass Paint | 1 个 ZIP |
| 5 | Drop Cast | 1 个 ZIP，含工程 |
| 6 | Stylized Water Shaders and Generator | 1 个 ZIP，含工程与脚本 |
| 7 | Better Lighting V2 | 1 个 ZIP |
| 8 | Stylized Forest Generator | 仅 TXT |
| 9 | Terra Paint | 3 个 ZIP，分别为工程和两组资产 |
| 10 | Fluid Kit | 1 个 ZIP，含水体资产工程 |
| 11 | Sci-Fi Texture Gen | 1 个 ZIP，内含两个压缩包 |
| 12 | Node FX | 1 个 ZIP，含脚本和图像 |
| 13 | Detail FX | 2 个 ZIP，均含资产工程 |
| 14 | Explode FX | 3 个 ZIP，含 VDB 体积数据 |

合计 11 项有本地 ZIP，共 16 个顶层压缩包；3 项仅有文本说明。资产包中的工程单独计入各包。主课工程表只统计课程素材目录中直接存放的工程。工作区内的三个课程推广快捷方式不计课节。
