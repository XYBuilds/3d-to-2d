---
name: rack-focus-reveal
description: 当使用者想在固定构图中把焦点从一个深度移到人物、道具或路标，让原本模糊的主体逐渐清晰时使用。根据项目的相机和渲染能力配置景深，按组确认后接入实际镜头。
---

# 移焦让模糊的主体显清

![课程演示：固定取景下观察车轮轮缘逐渐显清，并与后方山脊对照](assets/focus.gif)

**课程演示**取自 B471 英文原片第 46 节，01:16.8–01:19.3。盯住同一只车轮，观察轮缘何时能与道路分开，再看后方山脊在同一时刻有多清楚。演示中移动了对焦参考物 Empty.002，原片没有给出其最终深度。镜头适合让玩家从前景道具转而留意后方路标，或让一张脸从背景中显出来。有前后层次和可辨轮廓的画面最容易看出变化。

## 先确定镜头和焦点

请使用者指出游戏入口、镜头、起始清晰处、最终主体和用途，例如「在村口对话开始时，把焦点从近处木栏移到路标字面」。只读查看实际场景、相机/时间线、空间单位、运行平台、引擎及版本。查明项目使用的渲染管线、景深支持、深度纹理或独立图层，以及 UI 的合成顺序。查找已有焦距、景深、自动对焦及镜头切换逻辑；若同一时间有多个系统控制对焦，先确定由谁驱动这段镜头。

在画面中找两个可读的边缘，例如近处栏杆和牌上文字。锚点落在可见表面上，尤其留意模型原点是否在脚下或道具背面。对每个锚点计算相机前向深度 `z = dot(锚点世界位置 − 相机世界位置, 相机单位前向)`，换算为项目的距离单位；偏离画面中心的主体也按这个深度对焦。若锚点在裁剪范围外，或两个锚点同深度且必须先后清晰，向使用者指出具体对象，换参考点或商定图层方案。

## 给出本次参数表，等全部确认

逐项展示「参数、项目现值、拟用值及单位、来源、理由、确认状态」。用户已指定的值原样列入；没有现值的字段标为“未设置”。用实测结果替换下面的例子，只列实际选用路径的控制项。把项目额外开放的参数也列出，含准备沿用的现值。课程的手动试焦曾取 1.57 m 和 26.09 m，两者都是课堂试验读数；本次距离由当前镜头决定。

| 组 | 拟用值及理由（没有可沿用设置时的起点） | 可直接回复 |
| --- | --- | --- |
| 对象与范围 | 列出实际场景、相机、触发事件、用途和起止锚点路径。只作用于该镜头的世界画面，UI 在其后合成，保证文字可读。沿用镜位、旋转和视场角，保持两个观察边缘的位置稳定。 | “对象与范围按表。” |
| 焦点与距离 | 列出起始焦点及实测深度 D0、目标锚点及实测深度 D1，例如木栏 2 m → 牌面 6 m。固定物体取触发时深度；移动角色按帧重新计算目标眼部深度，以免焦点留在身后。 | “焦点与距离按表。” |
| 景深与强度 | 手动范围以主体所需清晰的前后厚度为依据，例如牌面前后半宽各 0.25 m，近、远模糊过渡各 1 m；近远均启用。Godot 的最大模糊量可从 0.1 开始。自定义模糊从 1080p 半径 4 px 开始，按输出高度缩放。物理镜头优先沿用项目镜头参数，列出焦距（mm）、光圈（例如 f/2.8）及计划采用的质量档；前后清晰宽度是观察目标，由光圈和焦距共同决定。 | “景深与强度按表。” |
| 时序与结束 | 沿用镜头事件；示例为事件触发后立即开始，0.8 s 平滑移焦，结束保持目标直到切镜。时长给玩家看清变化的时间。列出保持、退出恢复和重复触发的策略，建议同镜头重复触发从当前焦点续接。 | “时序与结束按表。” |

支持“全部按表执行”“过渡改 1.2 秒，其余全部按表”以及单组答复。仅回答一项就只记该项；复述任何冲突或依赖变化，列出尚待确认项。全部确认前只读取和拟案；确认后直接编辑目标项目。

## 驱动焦平面

触发时缓存原设置及当前起始焦点。令 `t = clamp(经过时间 / 时长, 0, 1)`，`s = t*t*(3−2*t)`，当前焦深 `F = D0 + (D1−D0)*s`；时长为零时直接到终点。正向和反向移焦使用同一计算。手动景深取近边界 `N = max(近裁剪距离, F−前半宽)`、远边界 `A = F+后半宽`。像素深度介于 N、A 之间时保留原色；沿两侧的过渡距离增加模糊，最远达到已确认强度。物理景深直接驱动焦深 F。

### Unity

- 核对当前质量档生效的管线及渲染器。URP 的 3D Renderer 在相机开启 Post Processing，将镜头专用 Volume 所在层加入该相机的 Volume Mask。为运行时 Profile 实例添加 Depth Of Field，启用相应字段的 override，选择 Bokeh；时间线或脚本每帧写 `focusDistance`，设置确认的 `aperture` 和 `focalLength`。Gaussian 只提供远侧模糊，需同时表现近远失焦时使用 Bokeh。物理字段的拟用值与当前镜头视场一起核对。[URP 景深字段](https://docs.unity3d.com/Packages/com.unity.render-pipelines.universal@14.0/api/UnityEngine.Rendering.Universal.DepthOfField.html)
- HDRP 在选中相机的 Frame Settings 启用景深，通过其 Volume Mask 选取独立 Profile，在 Depth Of Field 的 Manual 模式分别驱动近侧范围 `[max(0,N−近过渡), N]` 与远侧范围 `[A,A+远过渡]`，设置近、远最大半径。按项目版本核对标签及半径单位。Built-in 若已有 Post-processing Stack v2，使用相机 Post-process Layer 和对应层的 Post-process Volume，在独立的 Profile 中添加 Depth of Field，驱动 Focus Distance、Aperture 和 Focal Length。缺少可用景深的渲染器转用下述合成方案。[HDRP 景深](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@10.10/manual/Post-Processing-Depth-of-Field.html)

### Godot

Godot 4 的 Forward+、Mobile 在非透明背景的 3D 视口可用原生景深。先缓存活动 Camera3D.attributes 的原引用。为空时查该相机所在世界生效的 WorldEnvironment.camera_attributes，再按有效资源类型选择。

- **CameraAttributesPhysical**。复制有效资源为镜头专用副本，沿用原焦距（mm）、近远裁剪面、光圈和曝光设置。相机自带物理属性时将副本绑定给同一相机。若原来继承世界属性，直接挂物理资源会额外覆盖该相机的视场、宽高适配和裁剪面。此时保留节点原有投影，通过 `RenderingServer.camera_set_camera_attributes(camera.get_camera_rid(), copy.get_rid())` 只为该相机绑定副本，并在播放期间持有副本。每帧将 F 换算为米写入 `frustum_focus_distance`。结束时恢复原引用，原先继承的路径用同一 RenderingServer 方法传入空 `RID()` 恢复继承。[Godot 物理相机参数](https://docs.godotengine.org/en/stable/classes/class_cameraattributesphysical.html) · [Godot RenderingServer](https://docs.godotengine.org/en/4.4/classes/class_renderingserver.html#class-renderingserver-method-camera-set-camera-attributes)
- **CameraAttributesPractical 或未配置相机属性**。已有 Practical 时复制有效资源以沿用曝光等设置，两处都为空时新建 Practical，然后将镜头专用资源绑定到活动相机。启用 `dof_blur_near_enabled` 和 `dof_blur_far_enabled`，逐帧把 N、A 分别写入 `dof_blur_near_distance`、`dof_blur_far_distance`。将两侧 `*_transition` 设为已确认的正过渡距离（米），`dof_blur_amount` 写最大模糊量。结束时恢复原引用。[Godot 实用相机参数](https://docs.godotengine.org/en/stable/classes/class_cameraattributespractical.html)

用 AnimationPlayer 的镜头事件启动所选插值，按已确认的结束条件恢复。Compatibility、透明视口或纯 2D 项目按可用缓冲或图层走下述路径。

### 其他引擎或渲染器

有原生景深时优先将 F 绑定到活动相机的焦平面。只有场景色与深度缓冲时，在 UI 之前加全屏后处理，按该投影还原线性视深；按 N、A 与两侧过渡求归一化失焦量，用它缩放采样半径，模糊采样时剔除跨越前后景轮廓的样本。如果透明精灵未写入深度或场景只有平面图层，给可拆开的前景、主体、背景各自分配确认的代表深度并分别渲染到纹理。按各层深度与 F 的差值混合该层清晰与模糊图，再按原遮挡顺序合成；将所用图层、深度及半径加入确认表。只有一张合并图时，先请使用者提供可分层主体或深度遮罩。接入所需输入来自目标游戏场景。

## 应用与回看

全部确认后，在实际镜头中创建或调整上述资源，把驱动绑定到约定事件，保存场景和依赖。切镜时恢复缓存的设置或释放该镜头独享的效果，重进时重新取锚点。实际调用时从约定的游戏入口触发，依次看起点、中段、终点：近物先清晰，途中两侧清晰范围随焦点移动，结尾目标字形或轮缘达到预期，构图和 HUD 保持稳定。反向移焦时交换参照物。回报改动的资源路径、最终参数及实际运行结果；无法运行时写明待验证的镜头和观察点。
