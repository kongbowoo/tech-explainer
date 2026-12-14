# Tech Explainer（全球化技术讲解 Skill）

**将专家级技术材料转化为准确、易懂、可追溯的多语言技术讲解。**

[简体中文](README.md) · [繁體中文](README_ZH-TW.md) · [English](README_EN.md) · [日本語](README_JA.md) · [한국어](README_KO.md)

![Version](https://img.shields.io/badge/version-2.1.0-blue) ![Languages](https://img.shields.io/badge/languages-Multilingual-brightgreen) ![License](https://img.shields.io/badge/type-Skill-lightgrey)

Tech Explainer 是一个面向全球用户的通用技术知识讲解 Skill。它不只是压缩或改写专家文档，而是从目标读者的知识基础出发，识别概念、梳理前置依赖、解释真实技术机制，并通过源文档回指、术语表、配图和质量评审建立完整的理解路径。

**核心原则：技术准确性是统一的，讲解方式可以本地化。**

## 目录

- [核心能力](#核心能力)
- [多语言设计](#多语言设计)
- [工作流程](#工作流程)
- [七维质量评审](#七维质量评审)
- [快速开始](#快速开始)
- [项目结构](#项目结构)
- [技术图解生产流水线](#技术图解生产流水线)
- [协作技能](#协作技能)

## 核心能力

| 能力 | 说明 |
|---|---|
| 概念识别与排序 | 提取新手难以理解的术语、算法和机制，按知识依赖组织讲解 |
| 机制解释 | 结合准确定义、必要类比、输入/状态/流程/输出解释技术如何工作 |
| 源文档回指 | 关联可验证的章节、页码、图表、公式、代码或数据 |
| 多语言术语治理 | 保留标准术语和标识符，建立目标语言术语映射，保持全文一致 |
| 本地化表达 | 适配目标语言的表达、标点、排版和读者背景，不改变技术事实 |
| 类型化配图 | 根据机制选择架构图、流程图、时序图、状态图、数据流图或对比图 |
| 七维质量评审 | 检查准确性、完整性、一致性、可读性、语言规范、AI 写作痕迹和语体 |

## 多语言设计

- 支持多语言源文档，以及跨语言讲解。
- 用户明确指定输出语言时，严格遵循用户要求。
- 未指定输出语言时，默认跟随源文档的主要语言。
- 保留代码、命令、API、协议字段、文件路径、标准标识符和必要的英文术语。
- 术语优先遵循标准、规范和项目官方文档；必要时提供原文术语与本地化译名。
- 根据目标语言调整标点、数字、日期、单位和排版。
- 类比优先采用跨文化易理解的场景；本地化表达不能改变技术机制。
- 多语言版本保持技术事实、限制条件和来源引用一致，并分别进行质量评审。

当前仓库提供简体中文、英文、日文和韩文项目说明。Skill 的语言策略并不局限于这四种语言。

## 工作流程

1. **理解任务**：确认源文档范围、目标读者、学习目标、输出语言和交付格式。
2. **提取概念**：建立术语、算法、系统机制和必要前置知识清单。
3. **梳理依赖**：先解释基础概念，再解释机制、应用和影响。
4. **讲解机制**：用准确定义、必要类比和真实技术流程建立理解。
5. **建立回指**：将解释关联到源文档可验证的位置，不猜测页码或章节。
6. **治理术语与配图**：审计新增术语，建立术语表，并为关键机制设计图示。
7. **图解生产**：先定义图表结构，再用 AI 制作视觉元素、用 SVG/程序精确排版文字。
8. **评审与修订**：执行七维质量评审及图解质量门禁，修复确认的问题并复核受影响内容。

## 七维质量评审

| 维度 | 检查内容 |
|---|---|
| 准确性 | 技术事实、机制、参数、版本和因果关系 |
| 完整性 | 前置概念、关键步骤、假设、边界和异常场景 |
| 一致性 | 术语、数据、单位、正文、表格、图示和多语言版本 |
| 可读性 | 结构、句子、解释顺序、类比和图示是否适合读者 |
| 语言规范 | 目标语言的语法、拼写、标点、大小写和排版 |
| AI 写作痕迹 | 空洞套话、机械过渡、模板化排比和翻译腔 |
| 语体与语气 | 是否符合目标读者、用途和正式程度 |

问题分为事实错误、遗漏或不一致、表达优化。无法验证的技术声明必须标记为待验证，不得编造代码、证据或运行结果。

## 快速开始

### Claude Code 安装

~~~bash
git clone https://github.com/kongbowoo/tech-explainer.git ~/.claude/skills/tech-explainer
~~~

项目级安装可将仓库放入：

~~~text
.claude/skills/tech-explainer/
  SKILL.md
~~~

其他支持 Skill 的 Agent/客户端，请遵循其官方安装目录规范。核心入口是 [SKILL.md](SKILL.md)。

### 使用示例

- “Explain this English research paper in Simplified Chinese for a beginner.”
- “把这份中文架构文档讲解成英文版本，保留 API 和协议字段。”
- “日本語の仕様書を初心者向けに説明し、用語集と図を追加してください。”
- “이 기술 보고서를 초보자도 이해할 수 있도록 설명하고 핵심 용어를 정리해 주세요。”
- “为这份文档生成中英双语讲解，并检查两种语言中的技术结论是否一致。”

## 项目结构

~~~text
tech-explainer/
├── SKILL.md
├── README.md
├── README_EN.md
├── README_JA.md
├── README_KO.md
├── references/
│   ├── illustration-style.md
│   ├── typography-rules.md
│   ├── chinese-rendering.md
│   ├── technical-accuracy.md
│   ├── quality-gates.md
│   ├── language-policy.md
│   ├── terminology-guidelines.md
│   ├── localization-guidelines.md
│   └── quality-review.md
├── templates/
│   ├── chalkboard-style.md
│   ├── technical-diagram.md
│   ├── sequence-diagram.md
│   ├── architecture-diagram.md
│   └── explanation-template.md
├── scripts/
│   ├── validate_svg.py
│   └── render_svg.py
└── tests/
    └── internationalization-test-cases.md
~~~

## 技术图解生产流水线

v2.1.0 增加独立的技术插图生产规范：AI 负责黑板纹理、手绘元素和视觉素材；中文正文、技术术语、API、代码及图表标签通过 SVG/程序化排版真实渲染，避免图像模型直接绘制长段文字造成错字。交付前检查字体覆盖、文字裁切、箭头方向、时序逻辑、图表一致性和输出尺寸。

- [插图风格规范](references/illustration-style.md)
- [字体与排版规范](references/typography-rules.md)
- [中文文字渲染规范](references/chinese-rendering.md)
- [技术准确性规范](references/technical-accuracy.md)
- [图解质量门禁](references/quality-gates.md)
- [黑板风模板](templates/chalkboard-style.md)
- [时序图模板](templates/sequence-diagram.md)
- [SVG 校验脚本](scripts/validate_svg.py)
- [SVG 导出脚本](scripts/render_svg.py)

## 协作技能

- **diagram-design**：设计架构图、流程图、时序图、状态图、数据流图和对比图。
- **docx**：按需将 Markdown 讲解文档转换为 Word。

七维质量评审已内置，不依赖独立的文档评审 Skill。若协作技能或图片生成能力不可用，应明确说明限制，不得声称已生成实际图片或文件。

## 文档与规范

- [语言策略](references/language-policy.md)
- [术语规范](references/terminology-guidelines.md)
- [本地化规范](references/localization-guidelines.md)
- [七维质量评审](references/quality-review.md)
- [国际化测试用例](tests/internationalization-test-cases.md)
- [讲解文档模板](templates/explanation-template.md)

---

**从这里开始：** [SKILL.md](SKILL.md)
