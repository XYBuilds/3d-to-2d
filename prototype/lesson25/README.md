# 第 25 节单球材质复现对照

目标是 B471 原版第 25 节 01:04.000 的粉紫色球。原片为 24 fps，取第 1536 帧（从 0 起），裁框为左上 (836,171)、右下 (1220,555)。协调者事先登记了观察点，包括大块明暗分布、色块交界的粗糙纹理和较克制的亮面。课程视窗中的光标和选择边框不计入评审。

## 实验结果

**比较未完成。** 两组均交付了可重跑的首版，只有截图组交付了指定单球的同镜头变体。是否值得迁移，等待用户评图。协调者在进度消息中提前描述了视频组的构图偏差，用户可能据此辨认分组。本次反馈属于可能知晓分组的评价。

| 项目 | 仅截图 | 截图及第 25 节原片 |
|---|---|---|
| 首版 | [工程](screenshot/first/asset.blend) · [脚本](screenshot/first/reproduce.py) · [渲染](screenshot/first/render.png) | [工程](video/replay/asset.blend) · [脚本](video/replay/reproduce.py) · [渲染](video/replay/render.png) |
| 追加题 | [工程](screenshot/variant/asset.blend) · [脚本](screenshot/variant/edit.py) · [渲染](screenshot/variant/render.png) | 首版展示 12 球，未指认目标。未改材质，无可评变体 |
| 实际范围 | 一个球，保留共同起点的相机、几何、灯光、世界和 EEVEE 设置 | 完成图文提取、检索、生成、渲染、审查；场景包含 12 球、背景板、新相机和三盏灯 |
| 图像证据 | 可独立复跑。画面呈平滑高光，可与参考中的不规则块面直接比较 | 提取的 12 步能定位课程做法；首版的远景材质库无法与目标单球逐项同镜头比较 |
| 成本 | gpt-5.6-sol 独立会话，首版约 67 秒、两轮，追加题约 27 秒、一轮。无会话级 token 明细 | 同模型协调会话调用 BlenderLore/Codex CLI。首版及修复排查合计约 25 分 27 秒。首次完整提取 5 调用、270,412 tokens；生成和审查 2 调用、99,715 tokens。两段合计 370,127，另有环境探测及第二次提取，完整总量未知 |

两次独立会话只接收本阶段的任务，各用自己的输入输出目录，在同一主机运行；隔离采用目录与访问指令。目标图、起始工程经 SHA-256 核对一致，首版同为 30 分钟、最多两轮生成，实际模型调用量未配平。Blender 5.2.0，起始场景是 EEVEE。第一轮的快照和哈希先封存，再发相同追加题。课程原片、目标截图、教程插帧及成品工程在本地评审工作区留存。

## 原片与工程核查

01:04 的节点编辑器标明物体 `leaf`、材质 `leafs`。评审最后打开 `Shaders_style_2.blend`，确认该物体绑定此材质。第 6 步的 00:49–00:59 对应 Geometry Normal 与 Noise 使用 Linear Light 混合，第 7 步的 00:59–01:06 对应粗糙的明暗交界。工程中混合输出驱动 Voronoi，Position 接入 Principled 的 Normal；表面经过 Shader to RGB 和 Color Ramp，另有纹理和透明混合。这支持教程能定位原片操作。截图组用 Noise、Color Ramp 和 Voronoi Bump 近似，工程未复现上述整条路径。视觉评价允许等效实现。

视频组的[目标图记录](video/final_reference_status.json)把目标图列为辅助输入，并在冲突时优先采用教程步骤。其[自动审查](video/pipeline_review.json)通过了整组材质展示。用标题明确单球要求后，第二次提取在第 8 步时间校验处终止，[错误日志](video/focused-extraction.log)已保留。没有用人工挑出的球补成变体。

截图组把 Noise Scale 从 1.75 调为 1.30，并将三个色带位置从 0.24、0.39、0.53 调为 0.36、0.52、0.64。色值及相机、光照、世界、几何与渲染设置保持一致。以首版球内亮度第 35 百分位为固定阈值，暗部像素比例从 35.2% 上升至 40.0%。噪声尺度也改变了纹理尺寸；暗部覆盖增加与是否满足“只变宽”分别判定。[暗部测量](checks/dark-area.json)

## 独立重跑

在此目录的副本中运行下列 PowerShell 命令，脚本会把结果写回副本内。视频脚本依赖上级目录的 linked_source 配置和配套起始球，仓内已按此布局保存。按 BlenderLore 启动器的本地 CPU Cycles 设置重跑，协调者核对了两个首版及截图组变体全部像素，三张均与各自封存图一致。

```powershell
$blenderExe = 'C:/Program Files/Blender Foundation/Blender 5.2/blender.exe'
& $blenderExe -b start.blend --python-exit-code 1 -P screenshot/first/reproduce.py
& $blenderExe -b screenshot/first/asset.blend --python-exit-code 1 -P screenshot/variant/edit.py
$env:BLENDER_PIPELINE_RENDER_DEVICE_POLICY = 'local'
$env:VIDEO2BLENDER_CYCLES_BACKEND = 'CPU'
$env:VIDEO2BLENDER_RENDER_ENGINE = 'CYCLES'
$env:BLENDER_PIPELINE_FILM_TRANSPARENT = '0'
& $blenderExe -b start.blend --python-exit-code 1 -P video/replay/reproduce.py
```

BlenderLore 工具版本为 `1080b85faf561ba98fc1ad63238f4e9c00a32b6a`。视频会话补装了 Python 依赖，在本轮启动进程设置 UTF-8，并对单次 Windows 运行使用本地 fcntl 兼容替代。原始启动、工具修复、教程和封存记录保存在本机 D:/material-trial-20261202。
