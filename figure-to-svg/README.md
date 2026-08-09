# figure-to-svg

把用户提供的参考图片高保真重建为结构清晰、文字可编辑、元素可继续修改的原生 SVG，并同时生成预览与视觉对比文件。

[返回 Skill 总目录](../README.md#skill-目录)

## 适合解决什么问题

- 将论文框架图、流程图、概念图或科研信息图重建为可编辑 SVG。
- 恢复参考图中的模块、文字、箭头、表格、图例、坐标轴和图标。
- 为 Inkscape、Illustrator、Figma、Visio 或 svg2pptx 准备更易编辑的矢量文件。
- 在不嵌入原始位图的前提下，尽可能保留原图尺寸、位置、颜色与图层关系。

这个 Skill 的任务是“重建”，不是重新设计。它会优先忠于参考图，不会为了更美观而擅自调整结构。

## 重要：必须显式调用

当前消息必须包含精确标记：

```text
$figure-to-svg
```

推荐写法：

```text
使用 $figure-to-svg，把附件中的参考图重建为可编辑的原生 SVG。
```

以下情况不会触发：

- 只上传图片，没有写 `$figure-to-svg`。
- 只写普通文本 `figure-to-svg`，没有美元符号。
- 上一轮用过 Skill，但当前消息没有再次显式调用。
- 仅提出语义相似的“帮我画 SVG”请求。

## 输入要求

必须提供一张可读取的参考图片，可以是：

- 当前消息中的图片附件。
- 明确指出的本地 `.png`、`.jpg`、`.jpeg`、`.webp`、`.bmp` 或 `.tiff` 文件。
- 对话中可以唯一确定的参考图。

为了提高重建质量，建议：

- 尽量上传原始分辨率图片，避免聊天软件二次压缩。
- 保证文字清晰可辨，箭头端点和虚线节奏可见。
- 如果图片存在模糊文字，提供对应原文或术语表。
- 一次明确指定主要重建对象，避免多张图产生歧义。

没有可读取的参考图片时，Skill 会要求补充输入，不会凭空生成参考内容。

## 安装

必须复制完整目录，因为 Skill 会读取权威规范并运行验证脚本。

个人级 Codex 安装位置：

```text
$HOME/.agents/skills/figure-to-svg/
```

项目级安装位置：

```text
your-project/.agents/skills/figure-to-svg/
```

完整结构：

```text
figure-to-svg/
├── README.md
├── SKILL.md
├── agents/
│   └── openai.yaml
├── references/
│   └── reconstruction-spec.md
└── scripts/
    ├── validate_svg.py
    └── sanitize_svg_for_visio.py
```

`validate_svg.py` 只依赖 Python 标准库，建议使用 Python 3.9 或更高版本。SVG 渲染、叠加和差异图会使用执行环境中可用的渲染器或图像处理工具。

## 执行流程

### 1. 确认参考图

定位用户明确指定的图片，并以原始分辨率读取。画布宽高、宽高比和 `viewBox` 必须与原图一致。

### 2. 先测量，后编码

在编写 SVG 前建立元素清单和坐标模型，包括：

- 页面边距和主要对齐线。
- 模块、节点、标题、文本框与图标的边界框。
- 每条连接线的起点、终点、方向和路径。
- 字号、字重、换行、颜色、圆角和描边。
- 元素的前后图层关系。

### 3. 构建原生 SVG

使用 `g`、`rect`、`circle`、`line`、`polyline`、简单 `path`、`text`、`tspan` 和 `marker` 等可编辑元素。主要模块和连接线使用语义化唯一 ID。

禁止：

- 在 SVG 中嵌入原图、base64 或外部位图。
- 把所有文字轮廓化为 path。
- 使用自动描摹产生大量碎片路径。
- 用全局缩放掩盖坐标错误。
- 使用 `foreignObject` 或外部网络资源。

### 4. 结构验证

在 Skill 目录中运行：

```powershell
python scripts/validate_svg.py <canonical.svg>
```

验证器会检查 XML、画布尺寸、`viewBox`、重复 ID、外部资源、位图嵌入、marker 设置和可编辑元素结构。所有错误都必须修复。

### 5. 渲染、比较和校正

以原图尺寸渲染 SVG，并生成：

1. 同尺寸 PNG 预览。
2. 原图与重建图的并排对比。
3. 约 50% 透明度叠加图。
4. 像素或感知差异图。

至少完成两轮“渲染—比较—定点修正”。每轮重点检查画布、边距、模块位置、箭头端点、文字基线、图标比例、颜色和图层。

### 6. 最终复验

再次运行结构验证，并确认文字仍可编辑、没有嵌入位图、主要连接线不穿字、SVG 可直接在浏览器中打开。

## 输出文件

一次完整交付通常包括：

| 文件 | 用途 |
| --- | --- |
| `*_1比1矢量重建_v1.svg` | 可继续编辑的权威 SVG |
| `*_1比1矢量重建_v1.png` | 与原图同尺寸的 SVG 渲染预览 |
| `*_overlay.png` | 检查位置与尺寸偏差的透明叠加图 |
| `*_diff.png` | 定位像素或感知差异 |
| `*_side-by-side.png` | 可选的并排视觉比较 |

最终说明会报告画布尺寸、原生可编辑元素数量、字体、主要颜色、箭头类型、位图状态、文字可编辑性、svg2pptx 适用性、本轮校正重点和仍存在的微小差异。

## 调用示例

```text
使用 $figure-to-svg 重建附件中的论文流程图。

要求：
- 保持原始画布尺寸；
- 所有文字保留为可编辑文本；
- 不嵌入任何位图；
- 生成 SVG、同尺寸 PNG、overlay、diff 和并排对比图；
- 对无法辨认的文字标记为“待确认文字”，不要猜测。
```

## 验证脚本

### `validate_svg.py`

对权威 SVG 做只读结构验证，不会修改或扁平化作品。成功时会输出原生可编辑元素数量和警告数量。

```powershell
python scripts/validate_svg.py output.svg
```

### `sanitize_svg_for_visio.py`

这是保留给兼容工作流的入口。它会先验证，再原样复制文件，不会删除 `<defs>`、`<style>`、`<tspan>`、渐变、marker 或可编辑结构。

```powershell
python scripts/sanitize_svg_for_visio.py input.svg output.svg
```

## 质量边界

- 目标是高保真重建，但不会在存在可测偏差时虚报“绝对 1:1”。
- OCR 只作为辅助；无法确认的文字会明确标记并在交付说明中披露。
- 字体环境差异可能影响字宽和基线，需要通过渲染对比修正。
- 复杂滤镜、蒙版或视觉效果会在保真度、可编辑性和跨软件兼容性之间审慎取舍。
- 如果缺少渲染或比较工具，不会静默跳过；Skill 会说明具体阻塞项。

## 维护入口

- Agent 工作流：[`SKILL.md`](SKILL.md)
- 权威重建规范：[`references/reconstruction-spec.md`](references/reconstruction-spec.md)
- 结构验证器：[`scripts/validate_svg.py`](scripts/validate_svg.py)

如果 README 与权威规范不一致，应以 `references/reconstruction-spec.md` 和 `SKILL.md` 为准，并同步修正文档。
