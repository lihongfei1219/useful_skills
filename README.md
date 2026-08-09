# Academic Skills

面向学术研究与论文工作的可复用 AI Agent Skills 集合。

本仓库把科研工作流拆成边界清晰、可独立安装的 Skill。当前重点覆盖学术模型图提示词生成和参考图原生 SVG 重建，后续可继续扩展到论文写作、文献检索、数据分析、审稿回复与学术汇报等场景。

## 快速导航

- [Skill 目录](#skill-目录)
- [如何选择](#如何选择)
- [安装到 Codex](#安装到-codex)
- [仓库结构](#仓库结构)
- [开发约定](#开发约定)

## Skill 目录

| Skill | 解决的问题 | 主要输入 | 主要输出 | 调用方式 | 使用指南 |
| --- | --- | --- | --- | --- | --- |
| `code-to-figure` | 从代码、创新点和参考图中提炼论文模型图的绘制方案 | 模型代码、研究任务、创新点、可选参考图 | 创新点映射与可直接用于绘图工具的英文提示词 | 支持 `$code-to-figure` 显式调用，也允许按任务语义自动触发 | [查看详情](code-to-figure/README.md) |
| `figure-to-svg` | 将已有参考图高保真重建为可编辑的原生 SVG | 必须提供可读取的参考图片 | SVG、同尺寸 PNG、叠加图与差异图 | 仅在消息中出现精确标记 `$figure-to-svg` 时触发 | [查看详情](figure-to-svg/README.md) |

## 如何选择

### 你有模型代码，想先设计论文框架图

使用 [`code-to-figure`](code-to-figure/README.md)。它会分析代码中的输入输出、主要模块、数据流、训练或推理路径，并把创新点映射为清晰的视觉元素，最终生成英文绘图提示词。

### 你已经有一张参考图，想得到可编辑矢量版本

使用 [`figure-to-svg`](figure-to-svg/README.md)。它以参考图为准，逐元素测量并重建原生 SVG，同时保留可编辑文字、分组、箭头、渐变和语义化 ID，不会把原图作为位图嵌入 SVG。

### 你想把两者串联起来

可以先用 `code-to-figure` 生成模型图提示词并产出初版图片，再把确认后的图片交给 `figure-to-svg`，重建为适合继续编辑、论文排版和演示文稿使用的 SVG。

```text
模型代码 / 创新点
        ↓
  code-to-figure
        ↓
英文学术绘图提示词
        ↓
确认后的参考图片
        ↓
  figure-to-svg
        ↓
可编辑 SVG + PNG 预览 + 对比文件
```

## 安装到 Codex

Codex Skill 是一个至少包含 `SKILL.md` 的独立目录。可按使用范围选择个人级或仓库级安装。

### 个人级安装

将需要的 Skill 目录复制到：

```text
$HOME/.agents/skills/
```

Windows PowerShell 示例：

```powershell
git clone https://github.com/lihongfei1219/academic-skills.git
cd academic-skills

New-Item -ItemType Directory -Force "$HOME\.agents\skills"
Copy-Item -Recurse -Force .\code-to-figure "$HOME\.agents\skills\code-to-figure"
Copy-Item -Recurse -Force .\figure-to-svg "$HOME\.agents\skills\figure-to-svg"
```

macOS 或 Linux 示例：

```bash
git clone https://github.com/lihongfei1219/academic-skills.git
cd academic-skills

mkdir -p ~/.agents/skills
cp -R code-to-figure ~/.agents/skills/
cp -R figure-to-svg ~/.agents/skills/
```

### 仓库级安装

如果 Skill 只服务于某个项目，把目录放到该项目的：

```text
your-project/
  .agents/
    skills/
      code-to-figure/
      figure-to-svg/
```

Codex 通常会自动发现 Skill 变化；如果新安装的 Skill 没有出现，请重启 Codex。更多机制可参考 [OpenAI 官方 Build skills 文档](https://learn.chatgpt.com/docs/build-skills)。

## 调用示例

### 生成论文模型图提示词

```text
使用 $code-to-figure 分析我的模型代码，生成论文整体框架图提示词。

研究领域：医学图像分割
图类型：整体框架图
创新点：见下方说明
参考图：见附件
```

### 重建可编辑 SVG

```text
使用 $figure-to-svg，把附件中的参考图重建为可编辑的原生 SVG，
同时生成同尺寸 PNG、叠加对比图和差异图。
```

> `figure-to-svg` 采用显式调用门槛：当前消息必须包含完整的 `$figure-to-svg`，仅上传图片或只写普通名称都不会触发。

## 仓库结构

```text
academic-skills/
├── README.md
├── USAGE.zh-CN.md                 # 旧版教程兼容入口
├── code-to-figure/
│   ├── README.md                  # 中文使用指南
│   ├── SKILL.md                   # Agent 工作流与输出契约
│   ├── agents/
│   │   └── openai.yaml            # OpenAI/Codex 界面与调用元数据
│   └── references/                # 风格发现、提示词和参考图规则
└── figure-to-svg/
    ├── README.md                  # 中文使用指南
    ├── SKILL.md                   # 重建工作流与交付契约
    ├── agents/
    │   └── openai.yaml            # OpenAI/Codex 界面与调用元数据
    ├── references/
    │   └── reconstruction-spec.md # 1:1 原生 SVG 重建权威规范
    └── scripts/
        ├── validate_svg.py        # SVG 结构与可编辑性验证
        └── sanitize_svg_for_visio.py # 非破坏性验证并复制的兼容入口
```

## 文件职责

- `README.md`：面向使用者，说明用途、安装、调用和示例。
- `SKILL.md`：面向 Agent，定义触发边界、执行步骤、约束和最终输出。
- `references/`：按需加载的领域规范和详细参考材料。
- `scripts/`：需要确定性执行的验证或辅助脚本。
- `agents/openai.yaml`：Skill 的显示名称、默认提示词和调用策略。

## 开发约定

新增 Skill 时建议遵循以下结构：

```text
skill-name/
├── README.md
├── SKILL.md
├── agents/
│   └── openai.yaml
├── references/    # 可选
├── scripts/       # 可选
└── assets/        # 可选
```

提交前请确认：

1. 一个 Skill 只解决一个边界清晰的问题。
2. `SKILL.md` 的 `name` 和 `description` 准确描述触发条件。
3. 人类使用说明写入同目录 `README.md`，根目录只保留索引摘要。
4. 长规范拆入 `references/`，确定性操作优先放入 `scripts/`。
5. 显式调用型 Skill 在 `agents/openai.yaml` 中关闭隐式调用。
6. 文档链接有效，示例与真实输出契约一致。

## 项目状态

当前收录 2 个 Skill，主要围绕学术图形工作流。欢迎通过 Issue 或 Pull Request 提交问题、改进建议和新的学术 Skill。
