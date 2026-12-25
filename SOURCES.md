# Sources and rights · 证据与授权

[English](./README.md) · [简体中文](./README.zh-CN.md) · [Records](./data/cases.json)

Initial review on 2026-12-22. Five projects added on 2026-12-25. [Counts](./data/summary.json) group all solutions from the Ramp benchmark under one project. The index records claims by authors and testers. We did not run GPT-Ada. Dates refer to the cited publication, update or announcement. For X we use UTC. See each record for its date source.

同一评测的不同关卡共用一个项目编号。日期采用文章日期、教程更新时间或项目公告日期，不推断创作日期。每条记录单列日期依据、署名、来源与复用范围。

52 works and research cases plus 1 Ramp benchmark give **53 projects**. Indexing its 38 level solutions separately gives **90 index entries**.

52 件作品与研究案例，另有 1 个 Ramp 评测项目，共 **53 个项目**。将该评测的 38 个独立关卡解法分别列出，共 **90 个索引项**。

| Source / 来源 | Projects / 项目 | Index entries / 索引项 | Full / 完整 | Unique / 独立原词 | Partial / 部分 | No prompt (projects) / 无原词项目 | No prompt (entries) / 无原词索引项 | Copied / 复制 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| OpenAI | 17 | 17 | 5 | 16 | 2 | 10 | 10 | 0 |
| X | 31 | 31 | 6 | 6 | 0 | 25 | 25 | 0 |
| Ramp Labs | 1 | 38 | 0 | 0 | 0 | 1 | 38 | 0 |
| Higgsfield | 4 | 4 | 1 | 2 | 2 | 1 | 1 | 0 |
| Total / 合计 | 53 | 90 | 12 | 24 | 4 | 37 | 74 | 0 |

## How to verify · 核验方法

- **OpenAI** · The [games article](https://openai.com/index/next-generation-game-development/#d-characters) ties the four character studies to GPT-Ada. Choose a character and expand Prompt. The four 12-hour models are different assets. Their modeling text matches byte for byte. Ferret and Fox also have separate animation and effect instructions. The duck, helmet and game clips belong to their parent projects.
- **X** · The Arena examples reflect the tester’s published text. For the green mascot the [same author’s reply](https://x.com/chetaslua/status/2135067933361701347) points to the [original post](https://x.com/chetaslua/status/2135067930169917723). The reply and parent have the same conversation ID. One artwork counts once across posts and comparison clips. The [porch light](https://x.com/chetaslua/status/2135287260526588021) occupies the top panel. The [split-screen post](https://x.com/madmadhere/status/2135031647074656557) and [Higgsfield’s finished render](https://x.com/higgsfield_ai/status/2135078799570333973) show the same car sequence.
- **Robotics** · [OpenAI’s post](https://x.com/OpenAI/status/2135014457265009092) identifies the model in the [simulation and hardware montage](https://openai.com/index/voyager/#robotics). We group the entire montage as one entry. The vase retrieval and piano coaching have their own demonstrations. See [piano timecodes](./cases/piano.md#en).
- **Ramp Labs** · The [official thread](https://x.com/RampLabs/status/2135080136710263126) names GPT-Ada and [links the study](https://x.com/RampLabs/status/2135080144880726219). The [setup](https://labs.ramp.com/physics#setup) explains independent tasks. Each [solution](./README.md#physics) comes from the [interactive chart](https://labs.ramp.com/physics#novelty-title). We reopened each saved run and checked its level, objective, Ada label, high effort, winning attempt and visible board. We index one saved solution per level. An independent reviewer replayed nine levels to completion. The remaining outcomes rely on the publisher’s winning labels. The link opens the saved placement. Select Start to run it. The displayed goal alone does not establish the full model input. No leaderboard row or attempt count adds an entry.
- **Higgsfield** · [Tokyo Night](./cases/car.md#en) was previously indexed by its X clip. We now credit VANSY and Higgsfield via the production guide. Only the first prompt in step 4 and step 7 is marked as an original production instruction in each section. The other exercises were written later. [East Reach](./cases/east-reach.md#en) and [RIPTIDE](./cases/riptide.md#en) describe their production prompts but include placeholders or instructions for other tools. We cite the stages separately and leave those texts out of the verbatim count.
- **Anime Studio** · [Last Train](./cases/train.md#en) is one film. Its production guide shows downstream instructions written by Ada. We could not verify the director’s exact input to Ada.
- **Reports** · [Serving throughput and compression](./README.md#reports) are excluded. The rally car, Mazda study and forecast experiment lack explicit GPT-Ada attribution in the original announcements. We exclude remakes, legacy Ada names, hypothetical examples and unseen outputs.

## Counting text · 原词口径

Full means an explicit published prompt for at least one task. References, other steps and tool configuration may be unavailable. SHA-256 identifies distinct UTF-8 instruction strings. X hashes omit the label, surrounding whitespace, trailing media link and any separate attribution. Character hashes use the published, decoded text fields. Partial disclosures include coaching excerpts, a redacted developer log and production guides with editable fields. Level objectives are hashed separately. Complete instructions, partial evidence, downstream text and numeric reports are disjoint.

《东京之夜》原先按 X 上的同一支短片归档，现按制作指南归入 Higgsfield。第 4、7 步各有一条明确标为制作原词的指令，另写的教程练习均排除。East Reach 和 RIPTIDE 的制作步骤含占位符或下游工具指令，分步列明，未计入完整原词。

完整原词按至少一个具体任务的公开文本计。官方角色的四条相同建模指令只计一次。Arena 原词由测试者披露，未取得平台输入日志。钢琴教学片段、开发记录与含待填字段的制作指南只算部分披露。Last Train 的下游工具指令、宇宙学论文对初始任务的转述及物理关卡目标均不计原词。完整指令与演示视频请在原出处查看。

## December 25 additions · 12 月 25 日补录

The four developers describe their own projects. [OpenAI’s animation study](https://openai.com/index/animating-worlds/#making-a-scene-your-own) and its [accompanying clip](https://x.com/OpenAI/status/2135793096214683828) cover a single scene. The four developer posts do not include task prompts. The Carry lists 11 follow-up prompts for editing the same scene. We count their decoded text once each. The initial scene prompt and private session log are unavailable.

本轮收录四位开发者各自的项目和 OpenAI 的一项动画研究。研究中的不同镜头和角色变化合并计算。四位开发者的原帖未披露提示词。《The Carry》列出了 11 条后续编辑指令，按页面解码后的文本去重。初始场景的完整提示词和会话日志未公开。

## Discovery and reuse · 发现路径与复用范围

The original X leads came from a public use-case index and direct searches. Searches also covered Japanese, Korean, Russian and Chinese spellings, partner threads, quotes and replies. Chinese coverage led to the vase and piano demonstrations. Additional searches, post details and comments yielded no independent additions. Ramp Labs was discovered through X and credited to the publisher of the layouts. The category totals count primary sources only.

| Material | Scope checked |
|---|---|
| OpenAI articles and demonstrations | [Terms](https://openai.com/policies/terms-of-use/) and individual source pages. No permission to mirror the media or briefs was identified. None of the four 12-hour GLB files declared a reuse license in its metadata. |
| Author posts | [X terms](https://x.com/en/tos) and the linked posts. No author grant for republishing the selected media or prompts was found. |
| Higgsfield guides | Higgsfield §4.1 and individual guides. Download buttons and copy controls do not establish a license to publish the material in this gallery. No redistribution grant identified. |
| Physics layouts | [Ramp Labs study](https://labs.ramp.com/physics) and each saved layout. The viewer offers playback. No permission to rehost the game, board artwork, solutions or task text was found. |
| Previews | Nine editorial stills identify the projects below. Six also appear in the header. Full videos, downloadable models and prompt texts remain at their sources. |

## Preview credits · 预览出处

Compiled from public research pages and original posts. The creators retain their rights. Inclusion does not imply endorsement or permission to reuse the media. For credit corrections or removal, [open an issue](https://github.com/BeatAPI/awesome-gpt-ada-prompts/issues) with the work and its source.

本库汇总公开研究与创作者原帖。图片及作品权利归原权利人，收录不代表作者背书或许可转载。如需更正署名或移除预览，请通过 [Issues](https://github.com/BeatAPI/awesome-gpt-ada-prompts/issues) 提供作品名和出处。

The first two rows match the cover, left to right. 前两行按封面从左至右排列。

| Left · 左 | Center · 中 | Right · 右 |
|---|---|---|
| [Fox with the key · OpenAI](https://openai.com/index/next-generation-game-development/#visual-effects) | [Tree island · @kevin_t_ngo](https://x.com/kevin_t_ngo/status/2135912139743486128) | [Air guardian · OpenAI](https://openai.com/index/next-generation-game-development/#visual-effects) |
| [Ferret astronaut · OpenAI](https://openai.com/index/next-generation-game-development/#visual-effects) | [The Hollow Oath · @egebese](https://x.com/egebese/status/2135866201062649914) | [The Carry · OpenAI](https://x.com/OpenAI/status/2135793096214683828) |
| [Football tactics · @ailker](https://x.com/ailker/status/2135801733833965569) | [Bubble colony · OpenAI](https://openai.com/index/next-generation-game-development/#visual-effects) | [Indo GP · @ishaan_mittal_](https://x.com/ishaan_mittal_/status/2136363174714896833) |

## Guide citations · 制作指南书目

Four guide records use local references relative to the repository root. The publisher, title and step numbers identify each source. 四份制作指南按出版方、篇名和步骤定位，数据中的相对路径以仓库根目录为准。

<a id="guide-terms"></a>

Higgsfield · Terms of Use Agreement §4.1

<a id="guide-riptide"></a>

### Higgsfield · RIPTIDE

Higgsfield · 2026-12-22 · [Notes](./cases/riptide.md#en) · [中文](./cases/riptide.md#zh)

<a id="guide-riptide-step-3"></a> Stage 2 · RIPTIDE<br />
<a id="guide-riptide-step-4"></a> Stage 3 · RIPTIDE<br />
<a id="guide-riptide-step-5"></a> Stage 4 · RIPTIDE<br />
<a id="guide-riptide-step-6"></a> Stage 5 · RIPTIDE<br />
<a id="guide-riptide-step-7"></a> Stage 6 · RIPTIDE<br />
<a id="guide-riptide-step-8"></a> Stage 7 · RIPTIDE<br />
<a id="guide-riptide-step-9"></a> Stage 8 · RIPTIDE<br />
<a id="guide-riptide-step-10"></a> Stage 9 · RIPTIDE<br />

<a id="guide-last-train"></a>

### Higgsfield · Last Train

Higgsfield · 2026-12-21 · [Notes](./cases/train.md#en) · [中文](./cases/train.md#zh)

<a id="guide-last-train-step-3"></a> Step 2 · Last Train<br />
<a id="guide-last-train-step-4"></a> Step 3 · Last Train<br />
<a id="guide-last-train-step-5"></a> Step 4 · Last Train<br />
<a id="guide-last-train-step-6"></a> Step 5 · Last Train<br />
<a id="guide-last-train-step-8"></a> Step 7 · Last Train<br />
<a id="guide-last-train-step-9"></a> Step 8 · Last Train<br />

<a id="guide-east-reach"></a>

### Higgsfield · East Reach

Higgsfield · 2026-12-22 · [Notes](./cases/east-reach.md#en) · [中文](./cases/east-reach.md#zh)

<a id="guide-east-reach-step-3"></a> Step 3 · East Reach<br />
<a id="guide-east-reach-step-4"></a> Step 4 · East Reach<br />
<a id="guide-east-reach-step-5"></a> Step 5 · East Reach<br />
<a id="guide-east-reach-step-6"></a> Step 6 · East Reach<br />
<a id="guide-east-reach-step-7"></a> Step 7 · East Reach<br />
<a id="guide-east-reach-step-8"></a> Step 8 · East Reach<br />
<a id="guide-east-reach-step-9"></a> Step 9 · East Reach<br />

<a id="guide-tokyo-night"></a>

### Higgsfield · Tokyo Night

VANSY · Higgsfield · 2026-12-22 · [Notes](./cases/car.md#en) · [中文](./cases/car.md#zh)

<a id="guide-tokyo-night-step-4"></a> Step 4 · Tokyo Night<br />
<a id="guide-tokyo-night-step-7"></a> Step 7 · Tokyo Night<br />


Ramp Labs 关卡按唯一关卡号、任务目标摘要和成功布局链接交叉去重。同关卡不同难度、档位、尝试不重复计数。独立复核抽测了 9 个关卡，均回放通关。其余关卡仅核对发布方的成功标记与布局。

## Checks

Run `python3 -B scripts/catalog.py --check` for read-only validation of records, counts, prompt hashes, report exclusions, unique layout references, image integrity, bilingual pages and local links. Live URLs and rights require separate verification. Regenerate with `--write` after updating records or the source notes template.
