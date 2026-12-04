# tech-explainer

**技术文档新手讲解版生成技能**

[简体中文](README.md) | [English](README_EN.md)

- Skill name: `tech-explainer`
- Version: `1.6.0`
- Author: `kongbowoo`
- Category: `documentation`
- Language: Chinese (with English trigger phrases)

## 用途

将面向专家的技术文档转换为新手能读懂的配套讲解文档。核心方法是概念依赖排序、逐个概念拆解、生活化类比、源文档回指、自引术语审计、术语速查表、类型化配图，以及交付前七维质量评审（准确性、完整性、一致性、可读性、标点规范、AI 味和口语化）。

## 安装

将本仓库克隆到目标 Agent 支持的 skills 目录。Claude Code 的个人级技能目录示例：

```bash
git clone https://github.com/kongbowoo/tech-explainer.git ~/.claude/skills/tech-explainer
```

项目级安装可将仓库内容放入项目的：

```text
.claude/skills/tech-explainer/
  SKILL.md
```

具体安装目录以所使用的 Agent/客户端文档为准。

## 触发示例

- 把这篇技术白皮书讲给零基础的人听。
- 帮我给这份架构设计做一份新手配套讲解。
- 原理拆解一下，要求新人能看懂。
- Explain this technical document for beginners.

## 依赖与协作

可选协作技能：`diagram-design`、`doc-review`、`docx`。七维文档评审已内置于本技能；`doc-review` 可用于独立评审其他文档或执行更专门的评审工作。`diagram-design` 用于生成类型化配图；若目标环境未安装该技能，应明确说明限制，不得声称已生成图片。

## 文件

- `SKILL.md`：完整技能定义和工作流程。
- `README.md`：简体中文说明。
- `README_EN.md`：English overview.
