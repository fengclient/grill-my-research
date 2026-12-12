# grill-my-research

通过有针对性的追问，把模糊的研究想法变成可直接交给 Deep Research 工具执行的提示词。

适用于市场扫描、技术选型、学术综述、历史研究、政策比较、产品策略等主题。它帮助你明确研究要回答什么、哪些证据能回答、什么结果才算有用；默认交付提示词，不自动发起外部研究。

本项目采用 [Apache-2.0](LICENSE) 开源，可免费使用完整的提示词创作能力。

如果它对你有帮助，欢迎[通过支付宝 SkillPay 购买 ¥9.90 一次性买断版](https://skillpay.alipay.com/user/product?merchantId=2088702084897672&productId=P0806000211847585)，支持项目持续维护。开源版与购买版使用同一套核心内容；购买属于自愿支持，不是开源版的使用门槛。买家可永久使用所购版本，生成或改写提示词不限次数，不额外承诺终身更新或专属服务。已有买家权益不变。

## 安装到 WorkBuddy

下载 [GitHub Releases](https://github.com/fengclient/grill-my-research/releases) 中的独立 `grill-my-research-X.Y.Z.zip`，在 WorkBuddy 中选择「技能 → 添加技能 → 上传技能」。保留包内 SKILL.md 和全部 references 文件；无需配置 API Key 或单独部署服务。安装后新建会话并输入下面的使用示例。

这提供本地导入支持，不表示已被 WorkBuddy 官方市场收录。

SKU 核验客户端已迁到 [fengclient/skills](https://github.com/fengclient/skills)，作为独立实验性 Skill 维护，其云端服务仍为 ¥0.99／任务。

## 使用方式

在能够读取本仓库文件的 Agent 中输入：

```text
请读取本仓库的 skills/grill-my-research/SKILL.md，使用 grill-my-research：
我想研究开源知识库的技术选型，用于一个 20 人的研发团队。
先帮我找出问题中的盲点，再生成 Deep Research 提示词。
```

安装为 Codex skill 后，也可以使用：

```text
$grill-my-research 我想了解远程办公是否影响研发团队的创新能力。
```

提供已有提示词可以直接改写；提供充分背景可以直接生成。想省去访谈，可以明确说“先按合理假设出一版，并标明假设”；想深入梳理，可以说“逐个追问，直到研究问题清楚”。

## 工作方式

1. **明确用途**：研究服务于什么决策、解释或学习目标，谁会阅读结果。
2. **追问关键歧义**：识别预设结论、范围冲突和不可执行要求，优先解决会改变研究方向的问题。
3. **形成清楚的研究任务**：整理必要背景、关键问题和真正影响结果的约束。
4. **生成完整提示词**：说明期望成果与证据要求，让研究工具能独立执行并根据发现调整研究路径。

不设固定问卷，也不默认约定规格、字段、分类、来源数量或搜索预算。研究方法和所需细节由问题自然产生；用户已经给出的具体要求会完整保留。只要信息足以生成有用的提示词，就结束追问。

## 交付内容

- 一份可复制的完整 Deep Research 提示词，写清问题、必要背景、重要约束和期望成果。
- 存在重要假设或设计取舍时，附简短说明；不强制另交 Brief 或检查表。

“完整”意味着另一位研究者不依赖本次聊天也能理解任务，不意味着提示词越长越好。当前设计参考了官方关于问题、成果与约束的指导，以及清晰而不过度规定流程的原则，具体来源见[设计依据](docs/migration.md#当前设计依据)。

输出不绑定某个平台的按钮、API 或报告格式；实际联网、附件、数据库访问和执行时长取决于所使用的工具。无浏览能力时，提示词要求如实报告限制，不声称完成了检索。

## 安装到 Codex

Skill 位于 `skills/grill-my-research/`，无运行时依赖。在仓库根目录执行下列命令，将整个 skill 目录的内容复制到个人技能目录；如果已有同名 skill，命令会停止，以免覆盖：

```sh
skill_parent="${CODEX_HOME:-$HOME/.codex}/skills"
skill_target="$skill_parent/grill-my-research"
mkdir -p "$skill_parent"
if mkdir "$skill_target"; then
  cp -R skills/grill-my-research/. "$skill_target/"
fi
```

重新开启会话后使用 `$grill-my-research`。也可以不安装，直接要求 Agent 读取仓库中的 `skills/grill-my-research/SKILL.md`。

## 评测

[行为评测流程](evals/README.md) 包含六类请求、五项语义标准、独立盲评和负向对照。模糊目标案例覆盖澄清后继续生成的两轮对话。案例、评分规则和执行记录保留在仓库中，不随 skill 安装。

本次运行、失败修复与覆盖限制见 [2026-11-02 评测报告](evals/results/2026-11-02/report.md)。

检查已保存的执行证据：

```sh
python3 scripts/check-evals.py evals/results/2026-11-02
```

该命令检查结果完整性、文件摘要和独立评审结论，不会重新调用模型。重新运行模型需按评测流程创建新会话。通过这些案例只说明本次抽样行为符合要求，不证明后续研究结论正确。

## 版本与发布

提示词 Skill 的版本号以 [VERSION](VERSION) 为准，变化记录在 [CHANGELOG.md](CHANGELOG.md)。它使用 SemVer、带注释的 `vX.Y.Z` 标签和 GitHub Releases；发布包包含 skill 文件和开源许可证，并附 SHA-256 摘要。

```sh
python3 scripts/build-release.py --evals evals/results/2026-11-02
```

打包与版本管理见[发布说明](docs/releasing.md)，支付宝商品更新步骤见 [SkillPay 发布指南](docs/pay-service.md)。

## 项目文件

仓库文档与可独立安装的 skill 分开维护：

```text
grill-my-research/
├── README.md
├── LICENSE
├── VERSION
├── CHANGELOG.md
├── skills/grill-my-research/  # 可独立安装的提示词 Skill
├── docs/                     # 设计来源、安装和发布说明
├── evals/                    # 行为评测及既有证据
└── scripts/                  # 评测校验和发布打包
```

| 文件 | 用途 |
| --- | --- |
| [SKILL.md](skills/grill-my-research/SKILL.md) | Skill 入口、追问原则和生成流程 |
| [research-brief.md](skills/grill-my-research/references/research-brief.md) | 研究对话与适时结束追问的方法 |
| [prompt-template.md](skills/grill-my-research/references/prompt-template.md) | 可裁剪的提示词骨架与交付检查 |
| [examples.md](skills/grill-my-research/references/examples.md) | 历史理解、技术选择完整示例及跨领域行为案例 |
| [docs/migration.md](docs/migration.md) | 原模式的来源、保留项和泛化取舍 |
| [openai.yaml](skills/grill-my-research/agents/openai.yaml) | Codex 展示信息和默认调用示例 |

`grill-my-research` skill 从 `dt-my-research` 的研究提示词工作流提炼而来，移除了食品／饮料专属数据契约、Kimi 自动执行及市场地图导入流程。其行为评测聚焦提示词创作。
