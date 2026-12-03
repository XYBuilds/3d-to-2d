# 游戏视觉效果 skill

先看[效果清单与预览](../docs/effect-candidates/preview-v2.md)，再按下表找到对应的调用名称。清单里的图和短片来自课程演示或已注明的仓库小样。

## 在自己的游戏项目中调用

从本目录复制所选 skill 的**整个文件夹**到游戏仓库根目录的 `.agents/skills/`，保留其中的预览和参考资料。在该游戏项目里打开 Codex，输入 `$` 选择 skill，说明要处理的场景、对象和用途。只给自己使用时，也可将完整文件夹放在个人的 `~/.agents/skills/` 下。[Codex 本地 skill 发现规则](https://developers.openai.com/codex/skills/)

例如，打开一个有桥墩和水面的场景，选择「接触波纹」，告诉 Codex：“在这组桥墩与水面相交的地方加上预览里的波纹。”它会先读取当前引擎、渲染方式及目标对象，再按组列出每个参数的拟用值、来源和推荐理由。你可以回复“全部采用推荐”，也可以回复“波带宽度改为推荐值的一半，其余采用推荐”。所有项目都确认后，再把效果接入指定内容。

## 调用目录

| 效果 | 可复制的 skill |
| --- | --- |
| 布料飘动与拖曳 | [`cloth-flutter-and-drag`](cloth-flutter-and-drag/SKILL.md) |
| 手绘轮廓弯成立体薄面 | [`bend-drawn-silhouette`](bend-drawn-silhouette/SKILL.md) |
| 受压倒伏，向两侧让开 | [`part-rooted-foliage`](part-rooted-foliage/SKILL.md) |
| 轻薄碎片随风翻飞 | [`windblown-fragments`](windblown-fragments/SKILL.md) |
| 外轮廓描边，线宽随形变化 | [`variable-width-outline`](variable-width-outline/SKILL.md) |
| 沿路径逐段生长 | [`path-length-growth`](path-length-growth/SKILL.md) |
| 大色块上叠出手绘笔触 | [`hand-painted-surface-strokes`](hand-painted-surface-strokes/SKILL.md) |
| 镜头移动时的远近层视差 | [`layered-camera-parallax`](layered-camera-parallax/SKILL.md) |
| 微波倒影 | [`water-micro-ripple-reflections`](water-micro-ripple-reflections/SKILL.md) |
| 接触波纹 | [`water-contact-ripples`](water-contact-ripples/SKILL.md) |
| 薄片卷曲、穿孔烧蚀 | [`curling-sheet-burn`](curling-sheet-burn/SKILL.md) |
| 火舌跳动与明灭 | [`flickering-flame`](flickering-flame/SKILL.md) |
| 絮团堆叠的卡通云 | [`stacked-cumulus-clouds`](stacked-cumulus-clouds/SKILL.md) |
| 明暗分成色阶，交界带颗粒 | [`grainy-toon-bands`](grainy-toon-bands/SKILL.md) |
| 落地挤压回弹 | [`landing-squash-stretch`](landing-squash-stretch/SKILL.md) |
| 手绘步态循环 | [`hand-drawn-walk-cycle`](hand-drawn-walk-cycle/SKILL.md) |
| 局部雾层遮景 | [`local-fog-volume`](local-fog-volume/SKILL.md) |
| 移焦让模糊的主体显清 | [`rack-focus-reveal`](rack-focus-reveal/SKILL.md) |
