# Sources and rights · 证据与授权

[English](./README.md) · [简体中文](./README.zh-CN.md) · [Records](./data/cases.json)

Checked 2026-12-22. [Counts](./data/summary.json) group all solutions from the Ramp benchmark under one project. The index records claims by authors and testers. We did not run GPT-Ada. Dates refer to the cited publication, update or announcement. For X we use UTC. See each record for its date source.

同一评测的不同关卡共用一个项目编号。日期采用文章日期、教程更新时间或项目公告日期，不推断创作日期。每条记录单列日期依据、署名、来源与复用范围。

44 works and research cases plus 1 Ramp benchmark give **45 projects**. Indexing its 38 level solutions separately gives **82 index entries**.

44 件作品与研究案例，另有 1 个 Ramp 评测项目，共 **45 个项目**。将该评测的 38 个独立关卡解法分别列出，共 **82 个索引项**。

| Source / 来源 | Projects / 项目 | Index entries / 索引项 | Full / 完整 | Unique / 独立原词 | Partial / 部分 | No prompt (projects) / 无原词项目 | No prompt (entries) / 无原词索引项 | Copied / 复制 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| OpenAI | 16 | 16 | 4 | 5 | 2 | 10 | 10 | 0 |
| X | 27 | 27 | 5 | 5 | 0 | 22 | 22 | 0 |
| Higgsfield | 1 | 1 | 0 | 0 | 0 | 1 | 1 | 0 |
| Ramp Labs | 1 | 38 | 0 | 0 | 0 | 1 | 38 | 0 |
| Reddit | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Total / 合计 | 45 | 82 | 9 | 10 | 2 | 34 | 71 | 0 |

## How to verify · 核验方法

- **OpenAI** · The [games article](https://openai.com/index/next-generation-game-development/#d-characters) ties the four character studies to GPT-Ada. Choose a character and expand Prompt. The four 12-hour models are different assets. Their modeling text matches byte for byte. Ferret and Fox also have separate animation and effect instructions. The duck, helmet and game clips belong to their parent projects.
- **X** · The Arena examples reflect the tester’s published text. For the green mascot the [same author’s reply](https://x.com/chetaslua/status/2135067933361701347) points to the [original post](https://x.com/chetaslua/status/2135067930169917723). The reply and parent have the same conversation ID. One artwork counts once across posts and comparison clips.
- **Robotics** · [OpenAI’s post](https://x.com/OpenAI/status/2135014457265009092) identifies the model in the [simulation and hardware montage](https://openai.com/index/voyager/#robotics). We group the entire montage as one entry. The vase retrieval and piano coaching have their own demonstrations. See [piano timecodes](./cases/piano.md#en).
- **Ramp Labs** · The [official thread](https://x.com/RampLabs/status/2135080136710263126) names GPT-Ada and [links the study](https://x.com/RampLabs/status/2135080144880726219). The [setup](https://labs.ramp.com/physics#setup) explains independent tasks. Each [solution](./README.md#physics) comes from the [interactive chart](https://labs.ramp.com/physics#novelty-title). We reopened each saved run and checked its level, objective, Ada label, high effort, winning attempt and visible board. We index one saved solution per level. An independent reviewer replayed nine levels to completion. The remaining outcomes rely on the publisher’s winning labels. The link opens the saved placement. Select Start to run it. The displayed goal alone does not establish the full model input. No leaderboard row or attempt count adds an entry.
- **Higgsfield** · [Last Train](./cases/train.md#en) is one film. Its production guide shows downstream instructions written by Ada. We could not verify the director’s exact input to Ada.
- **Reports** · [Serving throughput and compression](./README.md#reports) are excluded. The rally car, Mazda study and forecast experiment lack explicit GPT-Ada attribution in the original announcements. We exclude remakes, legacy Ada names, hypothetical examples and unseen outputs.

## Counting text · 原词口径

Full means an explicit published prompt for at least one task. References, other steps and tool configuration may be unavailable. SHA-256 identifies distinct UTF-8 instruction strings. X hashes omit the label, surrounding whitespace, trailing media link and any separate attribution. Character hashes use the published, decoded text fields. The two partial records contain coaching excerpts and a redacted developer log. Level objectives are hashed separately. Complete instructions, partial evidence, downstream text and numeric reports are disjoint.

完整原词按至少一个具体任务的公开文本计。官方角色的四条相同建模指令只计一次。五条 Arena 原词是测试者披露，未取得平台输入日志。钢琴教学片段与开发记录只算部分披露。Last Train 的下游工具指令、宇宙学论文对初始任务的转述及物理关卡目标均不计原词。逐字文本与第三方原图只在原站查看。

## Discovery and reuse · 发现路径与复用范围

The original X leads came from a public use-case index and direct searches. Searches also covered Japanese, Korean, Russian and Chinese spellings, partner threads, quotes and replies. Chinese coverage led to the vase and piano demonstrations. Reddit searches, post details and comments yielded no independent additions. Ramp Labs was discovered through X and credited to the publisher of the layouts. The category totals count primary sources only.

| Material | Scope checked |
|---|---|
| OpenAI articles and demonstrations | [Terms](https://openai.com/policies/terms-of-use/) and individual source pages. No permission to mirror the media or briefs was identified. None of the four 12-hour GLB files declared a reuse license in its metadata. |
| Author posts | [X terms](https://x.com/en/tos) and the linked posts. No author grant for republishing the selected media or prompts was found. |
| Last Train | [Higgsfield §4.1](https://higgsfield.ai/terms-of-use-agreement#terms-4-1) and the guide. No redistribution grant identified. |
| Physics layouts | [Ramp Labs study](https://labs.ramp.com/physics) and each saved layout. The viewer offers playback. No permission to rehost the game, board artwork, solutions or task text was found. |
| Cover | Original BeatAPI editorial visualization of Rust file sizes in six directories of [jillclimb](https://github.com/openai/jillclimb/tree/0ebfe1cd020ea3e119eb54b6032e7ad606cece77). The Apache-2.0 code license is separate from the prompt transcript. The graphic measures repository files, including later changes. |

封面为 BeatAPI 原创文件分布图，六屏依次对应 jillclimb、build、willclimb、extensions、bin、tests，图形尺度取文件字节数相对值的平方根。该图不计作作品预览。未查到允许在此图库转发的第三方媒体授权，全部使用原站链接。Ramp Labs 关卡按唯一关卡号、任务目标摘要和成功布局链接交叉去重。同关卡不同难度、档位、尝试不重复计数。独立复核抽测了 9 个关卡，均回放通关。其余关卡仅核对发布方的成功标记与布局。

## Checks

Run `python3 -B scripts/catalog.py --check` for read-only validation of records, counts, prompt hashes, report exclusions, unique layout references, image integrity, bilingual pages and local links. Live URLs and rights require separate verification. Regenerate with `--write` after updating records or the source notes template.
