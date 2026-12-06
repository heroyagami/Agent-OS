# Task Router

这是可选进阶模式的轻量入口。日常只需通用提示词；先读项目规范，再按复杂度选择 T0–T2，高影响风险升 T3，出现新风险随时重判。

| 模式 | 判断信号 | 最少动作与加载 |
| --- | --- | --- |
| T0 直接执行 | 单一明确产物、低风险、局部且易撤销 | Core + 本路由；直接做并核对结果，不写长计划 |
| T1 轻量规划 | 多步但依赖简单，范围和方法基本已知 | 简短验收条件与步骤；需要领域方法时读对应 Skill；做产物检查 |
| T2 完整编排 | 跨模块/多产物/依赖复杂，或关键假设尚未验证 | 读取 task-orchestrator；按阶段选择领域 Skill 和对应 reference；记录依赖、验证与关键审查 |
| T3 风险加强 | 可能造成重大损失、敏感数据泄露，或重要外部发布、删除、资金、生产变更、高后果专业结论 | T2 + 风险/授权核对、回退与独立审查；缺失授权时停在高影响操作之前 |

T3 的正式独立审查由另一位获授权的人员/审查者承担；工具或任务授权不支持时，做有明确标记的自审，披露缺口。要求独立审查的闸门仍为阻塞，不能把角色切换说成独立审查。T3 不代表所有步骤都要反复请求确认。

## 领域路由

| 信号 | 读取 | 升级/组合条件 |
| --- | --- | --- |
| 投标、询价、报价响应、成套打印或邮寄 | [文档交付偏好](../docs/document-delivery-preferences.md) | 按本次指定格式及分封要求交付；多附件或多版本时加编排 |
| 跨阶段协调、复杂交付或 T2/T3 | [task-orchestrator](../skills/task-orchestrator/SKILL.md) | 只加载当前阶段需要的 reference |
| 封面、海报、UI、信息图、品牌视觉；粒子/流场/生成式动画 | [visual-design](../skills/visual-design/SKILL.md) · [procedural-visuals](../skills/procedural-visuals/SKILL.md) | 视频任务组合 video-production |
| 脚本、分镜、剪辑、声音、字幕、导出 | [video-production](../skills/video-production/SKILL.md) | 视觉阶段再读 visual-design，勿启动即读全部 |
| 功能、修复、架构、测试与发布 | [software-engineering](../skills/software-engineering/SKILL.md) | 先用项目原有工具链，生产变更升 T3 |
| Web 页面、CSS、浏览器 API、性能、无障碍与兼容性 | [modern-web-guidance](../skills/modern-web-guidance/SKILL.md) | 与 software-engineering 组合；按需检索少量指南，不加载整套知识库；纯后端和纯 Remotion 时间线任务不触发 |
| 调研、比较、证据整合、争议结论 | [deep-research](../skills/deep-research/SKILL.md) | 医疗/法律/财务等高后果结论升 T3，基础研究 Skill 不代替专业资质 |
| 长期/重复岗位、Agent团队设计、员工权限、跨Agent交接、语音入口 | [AI员工体系](../docs/agent-workforce-model.md) | 先区分 Agent/Skill/Workflow/Tool；无运行时或语音接口时只做设计，不声称已部署 |
| 新建/合并员工、团队架构设计、岗位注册与配置审查 | [agent-architecture](../skills/agent-architecture/SKILL.md) + [注册中心](../registry/README.md) | 先盘点现有组件；默认生成 draft，不自行批准、授予权限或部署 |
| 新任务分派、员工匹配、权限/预算核对、任务状态流转 | [agent-dispatcher](../skills/agent-dispatcher/SKILL.md) + [派单工作流](../workflows/agent-dispatch.md) | 只向 approved 且 runtime=running 的员工派单；无运行队列时只生成派单提案 |
| 成功经验提炼、重复错误复盘、候选 Skill 晋升 | [experience-curator](../skills/experience-curator/SKILL.md) + [晋升工作流](../workflows/experience-promotion.md) | 先脱敏再验证；未经维护者批准不修改共享 Skill/Core |
| 语音指令解析、对象确认、风险分级与语音派单 | [voice-command-router](../skills/voice-command-router/SKILL.md) + [语音指挥工作流](../workflows/voice-command.md) | 语音只作入口；高影响动作须会话认证、明确确认及原有审批 |
| 跨宿主运行时适配、宿主能力探测、任务事件归一化 | [Runtime Adapter](../runtime/README.md) | 先做真实 capability probe；未部署宿主不得派单；非原生幂等宿主须先接入持久化幂等账本 |

## 进阶能力的触发

- **方案竞选（arena）**：重要设计有不同可行路线、试验成本可控时，比对 2–3 个独立方案的实际证据，择优组合；小修改不触发。
- **多 Agent 分工（swarm）**：输入稳定、职责和文件不冲突、节省成本超过协调成本且宿主支持时才并行；主执行者统一整合并复验。
- **找茬审查（interrogate）**：重要设计/变更用不同视角或模型检验反例，必须提供可复现证据，不把模型意见当作测试结果。
- **纠错（correct）**：同类错误复发则定位根因，优先变成架构约束、类型/规则、自动检查或回归测试，而不是反复写提示词。
- **复盘（reflect）与定制（automate-me）**：完成重要任务后，将经过验证的方法沉淀为候选 Skill；仅根据实际可访问且获授权的历史实践提炼个人模式。

这都是可选的工作方法，不代表各宿主有同名命令。具体细则见 [任务编排](../skills/task-orchestrator/SKILL.md)，按需加载 references。

## 加载协议

1. 启动：明确启用进阶模式时读取 Core、本路由与当前范围内项目规范。原生 Skill 目录可用时只发现名称和描述。
2. 选择：只读取当前相关 `SKILL.md`。没有自动发现能力时按上表人工路由，由 Agent 实际打开文件。
3. 深入：到拆解、审查、验收阶段再读取该 Skill 点名的 reference；模板只在需要记录时打开。Markdown 链接不是自动导入。
4. 路径：仓库链接以文件所在目录解析；安装入口中的 `.agent-os/` 以宿主项目根目录解析。共享安装须改为实际绝对路径。
5. 续作：保存产物位置、已读文件版本、已验证证据和待办；恢复时先读摘要与变化部分，不重复注入整个知识库。
6. 退出：交付时给出产物、验证、缺陷与限制。路由是选择框架，不会自动创建 Agent、调用工具或授予权限。

例：改一句标题 → T0；单封面 → T1 + visual-design；含配音字幕的成片 → T2 + 编排 + 视频；删除生产数据 → T3，先准备可审查方案与恢复证据，再核对授权。

跨项目专业工作流按需读 [项目注册与执行](../runtime/project-routing.md)，先查已有项目；未授权或未部署只出方案。
