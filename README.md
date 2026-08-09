<div align="center">
  <img src="assets/academic-skills-banner.svg" alt="Academic Skills — 面向学术研究的 AI Agent Skills" width="100%" />
</div>

<div align="center">
  <br />
  <strong>把重复的科研工作，沉淀成可靠、可复用、可验证的 Agent 工作流。</strong>
  <br />
  <sub>面向论文写作、学术绘图与科研生产流程的开放 Skill 集合</sub>
  <br /><br />
  <a href="https://github.com/lihongfei1219/academic-skills">
    <img src="https://img.shields.io/badge/Skills-2-6C63FF?style=flat-square" alt="2 Skills" />
  </a>
  <a href="https://learn.chatgpt.com/docs/build-skills">
    <img src="https://img.shields.io/badge/Codex-Agent%20Skills-10A37F?style=flat-square" alt="Codex Agent Skills" />
  </a>
  <a href="https://github.com/lihongfei1219/academic-skills/commits/main">
    <img src="https://img.shields.io/github/last-commit/lihongfei1219/academic-skills?style=flat-square&color=4F7CAC" alt="Last commit" />
  </a>
  <br /><br />
  <a href="#skill-directory"><strong>浏览 Skills</strong></a>
  ·
  <a href="#quick-start"><strong>快速开始</strong></a>
  ·
  <a href="#repository-layout"><strong>仓库结构</strong></a>
  ·
  <a href="#contributing"><strong>参与共建</strong></a>
</div>

---

## 为什么是 Academic Skills？

通用 Agent 能回答问题，但严谨的科研任务往往还需要明确的输入边界、可复查的执行步骤、稳定的交付格式和领域规范。这个仓库把这些要求写进独立 Skill，让复杂工作流可以被反复调用，而不是每次从零解释。

<table>
  <tr>
    <td width="33%" align="center">
      <h3>🎓 学术场景优先</h3>
      <p>围绕论文、模型图、科研表达与出版工作流设计，而不是泛化的效率模板。</p>
    </td>
    <td width="33%" align="center">
      <h3>🧩 独立且可组合</h3>
      <p>每个 Skill 都能单独安装，也能串联成从研究代码到论文资产的完整流程。</p>
    </td>
    <td width="33%" align="center">
      <h3>✅ 强调可验证交付</h3>
      <p>通过输出契约、参考规范和验证脚本，降低结果漂移与“看起来完成”的风险。</p>
    </td>
  </tr>
</table>

<a id="skill-directory"></a>

## 🧭 Skill 目录

<table>
  <tr>
    <td width="50%" valign="top">
      <h3><code>code-to-figure</code></h3>
      <p><strong>从模型代码到学术绘图提示词</strong></p>
      <p>分析模型结构、数据流和创新点，结合可选参考图，生成适用于论文整体框架图、子模块图、训练流程图或推理流程图的英文提示词。</p>
      <p>
        <code>代码 + 创新点 + 参考图</code><br />
        ↓<br />
        <code>创新点映射 + 英文绘图提示词</code>
      </p>
      <p><strong>触发：</strong>支持 <code>$code-to-figure</code>，也允许语义匹配。</p>
      <p><a href="code-to-figure/README.md"><strong>查看完整使用指南 →</strong></a></p>
    </td>
    <td width="50%" valign="top">
      <h3><code>figure-to-svg</code></h3>
      <p><strong>从参考图片到可编辑原生 SVG</strong></p>
      <p>逐元素测量并高保真重建参考图，保留可编辑文字、分组、箭头和语义化 ID，同时生成同尺寸预览、叠加图与差异图。</p>
      <p>
        <code>可读取的参考图片</code><br />
        ↓<br />
        <code>SVG + PNG + Overlay + Diff</code>
      </p>
      <p><strong>触发：</strong>必须显式包含 <code>$figure-to-svg</code>。</p>
      <p><a href="figure-to-svg/README.md"><strong>查看完整使用指南 →</strong></a></p>
    </td>
  </tr>
</table>

> [!IMPORTANT]
> `figure-to-svg` 采用严格的显式调用门槛。只上传图片、只写普通名称或只在上一轮调用，都不会触发；当前消息必须包含完整的 `$figure-to-svg`。

## 🔄 一条可组合的学术绘图工作流

```mermaid
flowchart LR
    A[模型代码与创新点] --> B["$code-to-figure"]
    B --> C[英文学术绘图提示词]
    C --> D[确认后的模型图]
    D --> E["$figure-to-svg"]
    E --> F[可编辑原生 SVG]
    E --> G[PNG 预览与视觉对比]

    style B fill:#6C63FF,color:#fff,stroke:#5148D8
    style E fill:#10A37F,color:#fff,stroke:#087A5E
    style F fill:#EAF4FF,stroke:#4F7CAC
    style G fill:#EAF4FF,stroke:#4F7CAC
```

两个 Skill 可以独立使用，也可以首尾衔接：先从代码提炼论文图表达，再把确认后的图重建为适合继续编辑、论文排版和演示文稿使用的矢量资产。

<a id="quick-start"></a>

## 🚀 快速开始

### 1. 克隆仓库

```bash
git clone https://github.com/lihongfei1219/academic-skills.git
cd academic-skills
```

### 2. 选择需要的 Skill

Codex 会从个人级或仓库级 `.agents/skills` 目录发现 Skill。复制时请保留整个 Skill 目录，不要只复制 `SKILL.md`。

<details>
<summary><strong>Windows PowerShell：安装到个人目录</strong></summary>

```powershell
New-Item -ItemType Directory -Force "$HOME\.agents\skills"
Copy-Item -Recurse -Force .\code-to-figure "$HOME\.agents\skills\code-to-figure"
Copy-Item -Recurse -Force .\figure-to-svg "$HOME\.agents\skills\figure-to-svg"
```

</details>

<details>
<summary><strong>macOS / Linux：安装到个人目录</strong></summary>

```bash
mkdir -p ~/.agents/skills
cp -R code-to-figure ~/.agents/skills/
cp -R figure-to-svg ~/.agents/skills/
```

</details>

<details>
<summary><strong>安装到指定项目</strong></summary>

```text
your-project/
└── .agents/
    └── skills/
        ├── code-to-figure/
        └── figure-to-svg/
```

</details>

如果新安装的 Skill 没有出现，请重启 Codex。关于 Skill 发现位置、显式调用和隐式调用机制，可查阅 [OpenAI 官方 Build skills 文档](https://learn.chatgpt.com/docs/build-skills)。

### 3. 开始调用

```text
使用 $code-to-figure 分析我的模型代码，生成论文整体框架图提示词。
```

```text
使用 $figure-to-svg，把附件中的参考图重建为可编辑原生 SVG，
并生成同尺寸 PNG、叠加图和差异图。
```

<a id="repository-layout"></a>

## 🗂️ 仓库结构

```text
academic-skills/
├── assets/
│   └── academic-skills-banner.svg # GitHub 首页品牌横幅
├── README.md                       # Skill 总目录与快速入口
├── USAGE.zh-CN.md                  # 旧版教程兼容入口
├── code-to-figure/
│   ├── README.md                   # 中文使用指南
│   ├── SKILL.md                    # Agent 工作流与输出契约
│   ├── agents/openai.yaml          # OpenAI/Codex 调用元数据
│   └── references/                 # 风格、提示词与参考图规则
└── figure-to-svg/
    ├── README.md                   # 中文使用指南
    ├── SKILL.md                    # SVG 重建工作流
    ├── agents/openai.yaml          # OpenAI/Codex 调用元数据
    ├── references/
    │   └── reconstruction-spec.md  # 1:1 重建权威规范
    └── scripts/
        ├── validate_svg.py         # 原生 SVG 结构验证器
        └── sanitize_svg_for_visio.py
```

### 文件职责

| 路径 | 面向对象 | 职责 |
| --- | --- | --- |
| `README.md` | 使用者 | 说明用途、安装、调用方式与示例 |
| `SKILL.md` | Agent | 定义触发边界、执行步骤、约束和输出契约 |
| `references/` | Agent | 按需加载的领域规范与详细参考材料 |
| `scripts/` | Agent / 开发者 | 执行确定性的验证或辅助任务 |
| `agents/openai.yaml` | Codex | 配置显示名称、默认提示词和调用策略 |

## 🛠️ 创建新的学术 Skill

建议每个 Skill 聚焦一个可复用、边界清晰的学术任务：

```text
skill-name/
├── README.md
├── SKILL.md
├── agents/
│   └── openai.yaml
├── references/    # 可选：长规范与领域知识
├── scripts/       # 可选：确定性工具
└── assets/        # 可选：模板与资源
```

提交前请确认：

- [ ] `name` 与目录名一致，`description` 明确说明何时触发、何时不触发。
- [ ] 人类使用说明位于同目录 `README.md`，根 README 只保留摘要和入口。
- [ ] 长规范已拆入 `references/`，确定性操作优先沉淀为脚本。
- [ ] 显式调用型 Skill 已关闭隐式调用。
- [ ] 示例、文档与真实输出契约保持一致。
- [ ] 所有相对链接、脚本入口和交付文件已经验证。

## 🗺️ 未来方向

仓库当前聚焦学术图形工作流，后续适合继续拓展：

- 论文结构规划与 Nature 风格学术写作。
- 文献检索、引用核验与参考文献管理。
- 审稿意见拆解与逐点回复。
- 学术图表、数据可视化与投稿前检查。
- 论文阅读、组会汇报和学术演示文稿。

<a id="contributing"></a>

## 🤝 参与共建

欢迎通过 [Issues](https://github.com/lihongfei1219/academic-skills/issues) 提交使用问题、失败案例和新 Skill 建议，也欢迎通过 Pull Request 改进规则、文档、验证脚本与学术工作流。

贡献时请优先说明：任务场景、预期输入、可检查的交付物、触发边界，以及至少一个真实使用示例。

---

<div align="center">
  <sub>Built for researchers who want repeatable workflows, not one-off prompts.</sub>
  <br />
  <strong>Academic Skills · Research workflows as reusable agent capabilities</strong>
</div>
