# 论文提优与优秀论文因子学习工具包（数学建模）

> CUMCM 国赛全流程：选题方法 · 优秀论文因子学习 · 公开获奖论文案例拆解 · 论文工程工具（LaTeX/Word/三线表）

先说重点：**这里面有一套现成的「论文写作」工具，拿来就能用**——LaTeX / Word 论文骨架、科研三线表（CSV 一键生成）、出图 / 查错 / 排版检查脚本。写期末论文、课程论文同样适用。

## 从哪进

| 你是谁 | 看这个 |
|---|---|
| 写期末论文的同学 | [期末论文使用说明.md](cumcm-full-process-2026/期末论文使用说明.md)：三步走 + 复制给 AI Agent 的提示词 |
| 想看完整用法 / 脚本清单 | [完整使用说明（技能目录内 README）](cumcm-full-process-2026/README.md) |
| 打数学建模国赛 | [SKILL.md](cumcm-full-process-2026/SKILL.md) 总纲 + [全流程作战手册](cumcm-full-process-2026/references/全流程作战手册-2026.md) |
| 想学优秀论文因子 / 看案例 | [因子频率分析](cumcm-full-process-2026/references/因子频率分析.md) + [公开获奖论文拆解](cumcm-full-process-2026/references/公开案例-获奖论文拆解.md) |

## 装环境 / 装技能

- **装环境（Windows）**：下载 ZIP 解压后，进入 `cumcm-full-process-2026/` 目录运行
  `powershell -ExecutionPolicy Bypass -File .\一键安装.ps1`（只写 Word 加 `-NoLaTeX`；只缺 LaTeX 用 `LaTeX安装.ps1`）。
- **装成 AI 技能**：把 `cumcm-full-process-2026/` **整个目录**复制进你的 skills 目录——说明书、安装脚本、模板、脚本都在目录里，一起带走，不会丢。

## 目录结构

```
├── README.md                      # 本入口页
└── cumcm-full-process-2026/       # 技能本体（整目录复制到 skills/ 即可）
    ├── SKILL.md                   # 入口：何时用 + 规则 + 资产导航
    ├── README.md                  # 完整使用说明
    ├── 期末论文使用说明.md          # 同学三步走 + Agent 提示词
    ├── 一键安装.ps1 / LaTeX安装.ps1 # 环境安装（Windows）
    ├── references/                # 方法手册 + 公开获奖论文案例
    ├── scripts/                   # 配图 / 核查 / 渲染 / 打包 / 三线表 / Word 模板
    └── templates/论文骨架/         # LaTeX 论文工程骨架
```

提醒：赛事规则以当届官方手册为准；赛题原文与官方附件有版权，不要放进公开仓库；AI 给的参考文献和数据交之前自己核实。