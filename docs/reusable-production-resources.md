# 怎样从游戏画面找到可复用的课程方法

建议在现有课程索引里用玩家看得见的问题引路。每个候选方法用一句话写明它会改变什么，再给出可定位的原片段与演示工程。这样，新会话能先选方向，遇到分歧时再核对作者实际做了什么。[课程索引](course-inventory.md) · [研究问题 #5](https://github.com/XYBuilds/3d-to-2d/issues/5)

## 三个项目怎样让人找到并核查做法

| 项目 | 在项目里能怎样查 | 本课程可借鉴什么 |
|---|---|---|
| Blender Studio《Sprite Fright》 | 制作课目录收有角色磨损着色一课。制作人 Simon Thommes 在第 50 期日志中把这节课与 Ellie 的着色结果、Eevee 短片列在一起。公开目录可核对条目，完整课程标有订阅要求。[制作课目录](https://studio.blender.org/projects/sprite-fright/394e83f00b4b5c/) · [第 50 期制作日志](https://studio.blender.org/projects/sprite-fright/production-log/167/) | 把能看出效果的一帧或原片时间放在方法旁。AI 和用户能先用画面判断是否值得试，再去读操作。同一方法还能从课名或示例对象找到。 |
| Epic《Content Examples》 | UE 4.27 的材质目录把每个示例的编号、名字和可见效果列在同一行。打开 `Material_Nodes` 的 `1.4 Roughness`，能看到粗糙度变化怎样影响反射清晰度和高光宽度。[材质示例目录](https://dev.epicgames.com/documentation/en-us/unreal-engine/materials-content-examples?application_version=4.27) · [1.4 Roughness](https://dev.epicgames.com/documentation/unreal-engine/1.4---roughness?application_version=4.27) | 保留课节号，并在索引里写出候选方法各自解决的画面问题。例如道具混在背景里时，先分清是轮廓读不清，还是几种材质看起来一样。 |
| Godot《2D Lights and Shadows》 | 3.6 教程用截图展示改变剔除方向后哪些边会投影。资产库注明示例版本 `3.5-9e68af3` 和渲染器 `GLES 2`，对应提交中的场景可查 `Casters/ShadowCaster` 下的 `Occluder`。[教程与对照图](https://docs.godotengine.org/en/3.6/tutorials/2d/2d_lights_and_shadows.html) · [示例版本](https://godotengine.org/asset-library/asset/116) · [场景源码](https://github.com/godotengine/godot-demo-projects/blob/9e68af38d9f2712572ee079879d0a752990a36e7/2d/lights_and_shadows/light_shadows.tscn) | 工程入口写到对象、材质或节点。把影响结果的渲染条件和可观察的差异放在一起，新会话才知道该在目标引擎里核对哪一项。 |

## 用第 40 节走一遍

1. **从需求选课。** 假设用户说“背景一暗，小道具就看不清，但我想保留表面的色块”。可以在索引现有的“多种材质”一行补上两个入口：“外缘融入背景”指向第 40 节的粗细描边，“不同材质看起来一样”指向第 25 节的材质球。这让会话能解释为什么先试其中一个。[现有索引](course-inventory.md) · [第 40 节方法小样](https://github.com/XYBuilds/3d-to-2d/blob/6c0b74b5b70f8a810f2ca337400598822347d3ef/docs/prototype-outline/method.md)
2. **把回查入口写到疑问上。** 要看轮廓长什么样，可跳到 B471 根目录原版 `40.mp4` 的 `00:16` 看锅和水壶。要看粗细如何变化，可看 `01:45–02:15` 的法线位移和噪声。要核对壳为何只露出外沿，可打开 B471 下 `配套素材/素材/Chapter 6/3 Outline/outline_demo (2).blend`，查 Suzanne 的几何节点和 `lineart` 材质的背面剔除。时间和对象名取自已有方法小样。新会话需要能访问本地课程目录才可复核。[第 40 节回查记录](https://github.com/XYBuilds/3d-to-2d/blob/6c0b74b5b70f8a810f2ca337400598822347d3ef/docs/prototype-outline/method.md)
3. **用一次独立检索检验索引。** 下一次试用可只给新会话场景需求、索引入口和本地课程位置，记录它选了哪一节、依据哪个画面或工程设置、还缺什么。上一轮直接发了描边方法卡，已试到 WebGL 实现，尚缺自行检索和实际回查的记录。游戏里的线宽由目标镜头决定，最终沿用同镜头前后对照，由用户判断是否愿意采用。[上轮试用记录](https://github.com/XYBuilds/3d-to-2d/issues/4#issuecomment-7341095189) · [迁移验收约定](https://github.com/XYBuilds/3d-to-2d/issues/3#issuecomment-7340653830)
