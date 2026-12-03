# 游戏视觉效果 Skills

从下面的演示里挑一个效果，就能用 Codex 把它应用到自己游戏里的角色、道具或场景。这 18 个 skill 来自 B471 Blender 课程。调用时，skill 根据当前项目的引擎与渲染方式选择原生做法，按组列出全部可调参数及推荐值，等你确认后再接入目标对象。

**第一次使用**，把所选 skill 的整个文件夹复制到游戏项目的 `.agents/skills/`，在该项目中打开 Codex，输入 `$` 选择它。例如：

> 用 `$cloth-flutter-and-drag` 给主角颈后的披巾加上拖曳。跑动时让布尾慢半拍跟上，停下时自然垂落。

可以整组采用推荐，也可以只改一项。点击下面的效果名称即可打开对应 skill。[安装与调用指南](skills/README.md) · [课程出处与预览时间码](docs/effect-candidates/preview-v2.md)

演示图取自课程原片，外轮廓描边使用仓库小样的同镜头开关对比。

[水面与环境](#水面与环境) · [物体交互与变化](#物体交互与变化) · [风与角色动作](#风与角色动作) · [手绘外观与造型](#手绘外观与造型) · [镜头与构图](#镜头与构图)

## 水面与环境

| [微波倒影](skills/water-micro-ripple-reflections/SKILL.md) | [接触波纹](skills/water-contact-ripples/SKILL.md) |
| --- | --- |
| ![微波倒影](skills/water-micro-ripple-reflections/assets/water-reflections.gif) | ![接触波纹](skills/water-contact-ripples/assets/water-contact.gif) |
| 让池塘里的倒影随细波晃动。适合没有角色入水、也想让静水有动感的场景。 | 让亮色波纹贴着桥墩、浮石或角色的入水边缘。可与微波倒影叠加。 |

| [絮团堆叠的卡通云](skills/stacked-cumulus-clouds/SKILL.md) | [局部雾层遮景](skills/local-fog-volume/SKILL.md) |
| --- | --- |
| ![絮团堆叠的卡通云](skills/stacked-cumulus-clouds/assets/painted-cloud.jpg) | ![局部雾层遮景](skills/local-fog-volume/assets/fog.jpg) |
| 用鼓起的云瓣和凹处的成片阴影，让远空或浮岛边缘的云团显出厚度。 | 在洞口、林道或街角限定一片雾区。图中可对照两种密度下的远山轮廓。 |

## 物体交互与变化

| [薄片卷曲、穿孔烧蚀](skills/curling-sheet-burn/SKILL.md) | [沿路径逐段生长](skills/path-length-growth/SKILL.md) |
| --- | --- |
| ![薄片卷曲、穿孔烧蚀](skills/curling-sheet-burn/assets/paper-burn.gif) | ![沿路径逐段生长](skills/path-length-growth/assets/vine.gif) |
| 让符卡或信件随烧蚀前沿卷曲、穿孔，未烧到的字迹仍然清晰。 | 让藤蔓、冰脊或纹路沿路径逐段出现，叶片或晶刺随前端经过而显露。 |

| [受压倒伏，向两侧让开](skills/part-rooted-foliage/SKILL.md) | [火舌跳动与明灭](skills/flickering-flame/SKILL.md) |
| --- | --- |
| ![受压倒伏，向两侧让开](skills/part-rooted-foliage/assets/pressed-grass.gif) | ![程序火亮壳破碎上扬](skills/flickering-flame/assets/fire.gif)<br>![手绘火苗跳动](skills/flickering-flame/assets/painted-flame.gif) |
| 让角色脚边的草叶或麦穗向两侧伏低。观察球周围仍然直立的草叶，就能看清作用范围。 | 上图是亮壳不断裂开上扬的程序火，下图是保留暖色块的手绘火。两种火形共用一个入口。 |

## 风与角色动作

| [布料飘动与拖曳](skills/cloth-flutter-and-drag/SKILL.md) | [轻薄碎片随风翻飞](skills/windblown-fragments/SKILL.md) |
| --- | --- |
| ![固定旗面迎风翻卷](skills/cloth-flutter-and-drag/assets/cloth-wind.gif)<br>![移动系点带动布尾拖曳](skills/cloth-flutter-and-drag/assets/cloth-drag.gif) | ![轻薄碎片随风翻飞](skills/windblown-fragments/assets/wind-leaves.gif) |
| 上图的旗面固定在杆上，下图的系点向前移动、布尾慢半拍跟上。可分别用于旗帜和披巾。 | 让落叶、花瓣或碎纸顺着同一阵风漂移。每片翻转时，镜头里看到的面积都会变化。 |

| [落地挤压回弹](skills/landing-squash-stretch/SKILL.md) | [手绘步态循环](skills/hand-drawn-walk-cycle/SKILL.md) |
| --- | --- |
| ![落地挤压回弹](skills/landing-squash-stretch/assets/bounce.gif) | ![手绘步态循环](skills/hand-drawn-walk-cycle/assets/walk.gif) |
| 让史莱姆或掉落奖励在触地时压扁、离地时拉长，再恢复原形。 | 用触地和经过等手绘姿势组成步态，让角色的前进速度配合步幅。 |

## 手绘外观与造型

| [外轮廓描边，线宽随形变化](skills/variable-width-outline/SKILL.md) | [明暗分成色阶，交界带颗粒](skills/grainy-toon-bands/SKILL.md) |
| --- | --- |
| ![外轮廓描边，线宽随形变化](skills/variable-width-outline/assets/comparison.png) | ![明暗分成色阶，交界带颗粒](skills/grainy-toon-bands/assets/toon.jpg) |
| 看同镜头下描边关闭和开启的差别。装置外沿更容易辨认，中央灯窗仍然清楚。图来自仓库小样。 | 把受光模型分成清楚的明暗色阶，只在交界处打出颗粒。暗部宽度和颗粒尺度可以分别调整。 |

| [大色块上叠出手绘笔触](skills/hand-painted-surface-strokes/SKILL.md) | [手绘轮廓弯成立体薄面](skills/bend-drawn-silhouette/SKILL.md) |
| --- | --- |
| ![大色块上叠出手绘笔触](skills/hand-painted-surface-strokes/assets/terrain-paint.jpg) | ![手绘轮廓弯成立体薄面](skills/bend-drawn-silhouette/assets/drawn-surface.jpg) |
| 先铺能交代形体的大色块，再沿表面叠笔痕。图为课程风景的两个制作阶段，构图也有调整。 | 从左到右看平面轮廓、弯曲过程和完成的花瓣。换成羽毛或翅片，描线与填色也会一起弯曲。 |

## 镜头与构图

| [镜头移动时的远近层视差](skills/layered-camera-parallax/SKILL.md) | [移焦让模糊的主体显清](skills/rack-focus-reveal/SKILL.md) |
| --- | --- |
| ![镜头移动时的远近层视差](skills/layered-camera-parallax/assets/parallax.gif) | ![移焦让模糊的主体显清](skills/rack-focus-reveal/assets/focus.gif) |
| 镜头后移时，近处车辆与远山产生不同幅度的位移。可用于分层插画、主菜单或关卡开场。 | 盯住车轮边缘，看它在取景稳定时逐渐变清楚。可用同样的方法把注意力引向人物或路标。 |
