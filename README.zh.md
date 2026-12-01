# Feature Specs（功能规格工作流）

面向 **证据驱动交付** 的 Agent Skill：把需求、技术设计、交付进度与执行证据拆成独立事实源，
不为简单改动强加文档。

用于在项目中初始化或修复本地 `specs/` 工作流，为非平凡已跟踪功能创建或重构 `spec.md` /
`design.md` / `plan.md`，或在有界探索膨胀为实施时恢复「探索 → 交付」阶段边界。

同一个 skill 还支持可选的跨仓库协调模式，提供成员导航与组合证据规则；各组的业务契约和历史材料由该组维护。

## 何时使用

| 适用 | 不适用 |
| --- | --- |
| 工作流引入或修复 | 已有工作流下的常规实现 |
| 需求或设计发生实质变化 | 局部 bug 修复、测试、进度记录 |
| 用户明确要求 feature-spec | 已有项目路径可走的验证 |
| 探索退出 / 交付提升边界 | 可安全走 `Code → Verify` 的一次性局部改动 |
| 仓库组初始化、归属或导航修复 | 已有协调规则下的日常跨仓开发 |

项目本地 specs 工作流建立后，日常实现、测试、修复、进度与验证直接遵循该工作流；
不要仅因 skill 可用就初始化 `specs/`。

## 核心思路

按风险选择**最小工作流**：

| 工作流 | 适用场景 |
| --- | --- |
| `Code → Verify` | 明确、局部、可回滚的改动 |
| `Design → Plan → Code → Verify` | 关键假设已有证据 |
| `Explore → Draft Design → Spike → Findings → Revise Design` | 实质未知可能否定方案 |
| `Spike → Retrospective Design → Review → Reimplementation` | 用代码发现设计成本更低 |

只读审查默认在会话中报告发现，不创建 specs、探索或报告文件。已授权的实施按范围和风险选择
最小适用工作流，详见[项目侧审查边界](assets/specs/README.md#create-only-what-the-work-needs)。

### 事实源

| 文档 | 职责 |
| --- | --- |
| `spec.md` | 可观察结果、范围、约束、验收、功能状态 |
| `design.md` | 证据、不变量、假设、契约、替代方案、设计增量 |
| `plan.md` | 交付切片、门禁、进度、验证、回滚 |
| `explorations/*.md` | 有界探索的过程证据（不是动态设计或交付状态） |

文档之间链接，不要复制结论。不要新增第二个重复 plan 进度的任务看板。

### 证据语言

| 标签 | 含义 |
| --- | --- |
| `Observed` | 已直接证明的事实 |
| `Hypothesis` | 可证伪的候选判断 |
| `Open` | 缺失信息导致无法安全决策 |
| `Decision` | 经评审并在明确范围内接受的结论 |

探索前先对未知分类：`Requirement decision`、`Contract evidence gap`、`Technical hypothesis`、
`Implementation concern`。完整词汇见
[references/evidence-model.md](references/evidence-model.md)。

## 快速开始

在本 skill 目录下，向目标仓库初始化：

```bash
# 仓库非空或约定不明时，先 dry-run
python3 scripts/init_feature_specs.py --dry-run /path/to/repo

python3 scripts/init_feature_specs.py /path/to/repo
```

默认单仓模式行为：

- 仅复制核心资产：`specs/README.md` 与 `spec` / `design` / `plan` 模板
- 拒绝覆盖与内置副本内容不同的文件
- **不**修改 `AGENTS.md`

初始化之后：

1. 按项目适配状态枚举、验证命令、ADR 位置与模块词汇。
2. 仅当仓库 `AGENTS.md` 尚未指向 `specs/README.md` 时，补一句路由说明。
3. 用于真实功能前，删掉无关占位内容。
4. 按仓库文档语言本地化新建 prose（`assets/demo/zh-CN/` 是非权威的简体中文示例；
   语义真源为 `assets/specs/`）。

## 可选的跨仓库模式

可以直接让 `$feature-specs` 为指定仓库组建立协调工作流，也可以从本项目执行：

```bash
python3 scripts/init_feature_specs.py /path/to/group-workspace --cross-repo \
  --repo api=../service-api --repo worker=../worker --repo deploy=../deploy --dry-run

python3 scripts/init_feature_specs.py /path/to/group-workspace --cross-repo \
  --repo api=../service-api --repo worker=../worker --repo deploy=../deploy
```

成员路径相对于协调仓库根目录解析，也可使用绝对路径；成员必须是已有 Git checkout。
协调目录可以尚不存在，dry-run 不会创建它。

跨仓模式在核心模板之外生成 `repositories.json`、根目录协作规则、功能与证据索引、跨仓流程补充，
以及可独立运行的 Codex 启动脚本。所有文件沿用冲突时拒绝覆盖的规则；初始化器不修改成员仓库，不执行 Git。

完成接入还需按实际情况填写仓库职责、本地化文案、登记已有功能归属，并在成员仓库连接导航。
同一个成员属于多个组时，在本仓同一导航页面按主题登记各组。详细规则见
[跨仓库接入指南](references/cross-repo.md)。

在生成的协调仓库运行：

```bash
python3 scripts/start_codex.py --dry-run
python3 scripts/start_codex.py
```

支持原生 `AGENTS.md` 的新版 Claude Code 可从同一工作区根目录启动，每个映射成员使用独立的
`--add-dir` 参数，例如：

```bash
claude --add-dir '../service-api' --add-dir '../worker' --add-dir '../deploy'
```

先确认原生支持在实际会话中可用，不能仅凭版本号认定已加载。手动参数需随 `repositories.json` 更新。
已有 `CLAUDE.md` 导入或指向 `AGENTS.md` 的软链接可以保留。
按 [Claude 接入说明](references/cross-repo.md#initialize-the-coordination-files)检查实际加载策略、
会话上下文和 skill 安装。目录授权不自动加载成员或群组指引；仍需沿适用入口和本地跨仓导航读取规则。

日常工作遵循该组已经落地的规则。生成的工作区和启动脚本不依赖 skill 安装位置，也无需参考某个既有协调仓库。

成员导航需要链接“功能 → 本仓职责 → 本仓交付记录或整体计划中的本仓切片 → 整体功能”。
独立交付的子功能可以有本仓 specs；简单贡献不必复制整套 spec/design/plan。

从单个代码仓进入设计时，默认由当前 agent 在本仓继续设计与开发。打开或派发其他仓库的 agent 前，
先按[协作触发规则](assets/optional/cross-repo/specs/cross-repo.md#decide-whether-collaboration-is-needed)
判断是否确需其他仓库参与；属于仓库组、只读依赖或少量配套修改均不自动触发协作。

成员 tab 默认为项目 tab，每个参与项目在当前 group 内默认由一个受管理 tab 推进。项目 tab 在已授权范围内，
依据已接受的 specs 自主探索、实现、验证、纠错并写回进度，无需逐项派发任务。若变更的负责项目或各项目职责
不清楚，先讨论澄清，再实施该变更。详见[项目 tab 自主推进规则](assets/optional/cross-repo/specs/cross-repo.md#project-tabs-and-autonomous-progress)。

### 可选 Herdr 成员 tab

在跨仓初始化命令中增加 `--herdr`，生成 `HERDR.md`、`herdr.json` 和 `scripts/open_repo_tab.py`。
在生成的协调仓库执行：

```bash
python3 scripts/open_repo_tab.py --workspace <Herdr工作区ID> --repo api --agent codex --dry-run
python3 scripts/open_repo_tab.py --workspace <Herdr工作区ID> --repo api --agent codex
python3 scripts/open_repo_tab.py --workspace <Herdr工作区ID> --repo api --agent claude --model opus
```

工具只打开选定成员，优先复用当前 group 创建的受管理 tab 和会话；没有时创建，不复用用户单独打开的 agent，
即使它使用相同 checkout。可用 `--prompt` 向就绪 agent 派发明确任务。
本机专用的 shell 前置命令放在仓库外的主机配置中。成功、审批、启动失败或超时都保留开发 tab 和 agent，
供后续继续交互。接入细节见 [Herdr 指南](references/herdr.md)。

仓库组 `herdr.json` 只保存共享默认值；本机配置从 `$XDG_CONFIG_HOME/feature-specs/herdr.json`
读取（默认 `~/.config/feature-specs/herdr.json`），分别配置 Codex 和 Claude。主机配置按字段覆盖，
数组整体替换，`[]` 清除继承值，省略字段则沿用组默认值。新机器没有该文件时使用组默认值。
可通过 `--dry-run` 查看生效的前置命令、原生参数和已加载配置路径。

需要临时指定模型时，可以在对话中说“用 Opus 打开 Claude tab”，或传入 `--model <模型>`。
该参数只覆盖本次启动的模型参数，不修改配置。不指定时不额外传模型参数；若原生参数也未指定模型，
则使用 Claude 当前默认模型。若受管理 tab 中已有运行的 agent，工具会返回错误及保留的会话标识，
不会派发任务；不带 `--model` 可继续原会话。

仅 Claude tab 支持本次启动的 `--effort low|medium|high|xhigh|max`，也可以在对话中指定。
优先使用显式参数，其次沿用配置中的原生 effort 参数；均未指定时请求 `max`。
模型不支持 `max` 但支持 `xhigh` 时由 Claude CLI 降为 `xhigh`；更低档位及环境覆盖规则见
[Herdr 指南](references/herdr.md)。复用已有会话时不改变 effort；显式传入启动覆盖项会报错并保留会话。

安装后，Agent 先判断任务是否满足协作触发条件；未明确选择其他后端且不存在待核验的 Paseo 上下文时，再检测 `HERDR_ENV=1`
及 CLI/server 是否可用兼容，按任务需要打开或复用成员 tab。用户明确禁用时优先遵从，其他环境沿用普通跨仓流程。
在 Herdr 中让 skill 初始化仓库组且未选择其他后端、也不存在待核验的 Paseo 上下文时，默认包含 `--herdr`；
直接运行初始化器仍由显式参数决定输出。

### 可选 Paseo 成员 agent

在跨仓初始化命令中增加 `--paseo`，生成使用 Paseo 原生 agent 的 `PASEO.md`：

```bash
python3 scripts/init_feature_specs.py /path/to/group-workspace --cross-repo --paseo \
  --repo api=../service-api --repo worker=../worker
```

可以同时传入 `--herdr --paseo` 安装两个选项。任务中的显式选择优先于仓库组默认，两者都优先于环境自动选择。
没有显式选择时，Agent 检测到 `PASEO_AGENT_ID` 后，会向选定的本地 daemon 做只读查询；核对完整 ID、会话启动目录、
未归档状态及原生操作可用性后，对需要协作的任务自动选择 Paseo，优先于 Herdr，无需再次指定。
上下文无法核验时回退到普通流程。识别环境本身不触发协作，也不覆盖用户禁用委派等约束。

在已授权的仓库组初始化中，skill 自动选择 Paseo 后默认包含 `--paseo`；直接调用初始化器仍由显式参数决定输出，
不探测运行环境。

指南通过原生 `paseo run/send/inspect/wait` 操作成员 agent，用组和成员标签识别受管理会话，明确指定成员 checkout，
新成员默认继承已核验主 agent 的 provider、mode、模型和 thinking；任务或仓库组的显式配置优先。
指南将解析后的配置通过 CLI 参数传入，并检查 provider 与模型是否支持。已有成员沿用原会话配置，
完成或超时后保留 agent 和 workspace。Provider 配置由 Paseo 管理，不复用 Herdr 的 shell
前置命令和原生参数；无需新增控制脚本。接入步骤见 [Paseo 指南](references/paseo.md)。
目前核对了 Linux 上 Paseo 0.17.4 的 CLI 契约，并在真实本地 Claude 会话中验证了上下文识别和选择决策；
真实会话验证未覆盖启动配置继承、成员实际派发、写权限或其他 provider，实际范围见[交付记录](specs/20261130-paseo-selection/plan.md)。

## 仓库结构

```text
feature-specs/
├── SKILL.md                      # Skill 入口：调用时机、规则、校验
├── agents/openai.yaml            # Agent 界面元数据
├── assets/
│   ├── specs/                    # 安装到项目中的核心模板
│   │   ├── README.md
│   │   └── _template/
│   │       ├── spec.md
│   │       ├── design.md
│   │       └── plan.md
│   ├── optional/
│   │   ├── exploration.md       # 可选的有界探索模板
│   │   ├── cross-repo/          # 可选协调文件及独立启动脚本
│   │   ├── herdr/               # 可选成员 tab 指南、配置与工具
│   │   └── paseo/               # 可选原生成员 agent 指南
│   └── demo/zh-CN/               # 中文初始化示例（非权威）
├── references/
│   ├── evidence-model.md         # 认知标签、未知分类、证据类别
│   ├── cross-repo.md             # 按需读取的仓库组接入及修复规则
│   ├── herdr.md                  # 可选 Herdr 接入与会话保留规则
│   └── paseo.md                  # 可选 Paseo 选择与原生 agent 操作
├── scripts/init_feature_specs.py # 安全的项目/协调工作区初始化器
└── tests/
    ├── test_initialization.py    # 初始化器与生成后启动脚本的行为验证
    └── test_herdr_tabs.py        # 可选 Herdr 生命周期与启动准备验证
```

## 项目侧工作流（初始化后）

除非项目另有约定，功能目录默认命名为 `YYYYMMDD-feature-name`。只创建工作真正需要的文档：

| 场景 | `spec.md` | `design.md` | `plan.md` |
| --- | --- | --- | --- |
| 明确的一次性局部变更 | 可选 | 可选 | 可选 |
| 不跟踪的有界探索 | 可选 | 必需 | 不创建 |
| 跨会话跟踪的功能 | 必需 | 按不确定性需要 | 按交付复杂度需要 |
| 多切片交付 | 必需 | 已验证，或说明为何不需要 | 必需 |

若存在 `plan.md`，则必须存在 `spec.md`。切片完成以可观察结果与门禁为准，
不以创建文件或抽象为完成条件。

### 设计优先

```text
想法 → 规格（已跟踪时）+ 草稿设计
    → 可选探索 → 修订 / 验证设计
    → 计划 → 生产实现 → 验证
```

### 原型优先

```text
想法 → 有界探索 → 回顾式设计 → 评审
    → keep / rework / discard
    → 验证设计 → 计划 → 生产实现 → 验证
```

探索或保留的原型**不是**自动变成生产实现。`keep` 仅表示原型代码可以留下；
在跨会话或多切片扩展前，须使对应 design 达到 `Validated`，并创建 plan
（或项目已定义的等效交付记录）。

对发生实质设计变化的交付，在现有最终验证中检查最终实现、设计与公开说明是否一致，以及
中间方案留下的状态、适配层和约束是否仍有必要，详见[完成边界](assets/specs/README.md#completion-boundary)。

## 项目权威

1. 先阅读最近的项目指引与既有文档工作流。
2. 除非用户要求替换或修复，否则遵循现有项目约定。
3. 协议、模块、测试、部署等项目规则放在仓库内，不写进本 skill。

## 验证

使用 Python 3.9+ 执行初始化器（含 Paseo 安装）、生成后启动脚本及可选 Herdr 工具的行为测试：

```bash
python3 -m unittest discover -s tests -v
```

测试使用临时本地 checkout 及替身 Codex/Herdr 可执行文件，验证文件行为、原生参数、准备顺序、
会话复用和失败后保留；不代表 Agent 决策、实际沙箱权限或真实集成链路已通过验证。
Paseo 测试覆盖可选安装与两种选项共存，不覆盖原生 agent 的实际运行。

## 文档

| 文档 | 语言 |
| --- | --- |
| [README.md](README.md) | English |
| [README.zh.md](README.zh.md) | 简体中文（本文件） |
| [SKILL.md](SKILL.md) | 面向 Agent 的 skill 规则 |
| [assets/specs/README.md](assets/specs/README.md) | 安装到项目后的 specs 工作流说明 |
| [references/evidence-model.md](references/evidence-model.md) | 证据与决策模型 |
| [references/cross-repo.md](references/cross-repo.md) | 可选仓库组工作流接入 |
| [references/herdr.md](references/herdr.md) | 可选 Herdr 成员 tab |
| [references/paseo.md](references/paseo.md) | 可选 Paseo 原生成员 agent |

中文初始化形态可参考 [assets/demo/zh-CN/](assets/demo/zh-CN/)，
其中 `specs/README.md` 与 `AGENTS.md` 为示例，不替代 `assets/specs/` 语义真源。

## 许可

除非仓库所有者另有说明，使用与改编条款与承载本 skill 的项目或 skill 包保持一致。
