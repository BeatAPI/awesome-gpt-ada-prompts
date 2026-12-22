# Evidence and reuse · 来源与授权

[English](./README.md) · [简体中文](./README.zh-CN.md) · [Records](./data/cases.json)

**2026-12-22 · 45 works.** The unit is a distinct deliverable. One creator can publish multiple works, and one work can have several posts. Attribution is based on public statements by publishers, collaborators or testers. These are source checks, without independent model runs.

**统计单位为独立作品。** 同一作品的不同机位、剪辑、平台和更新合并。依据发布者、参与者或测试者的一手披露核验归属，未自行调用模型。日期为源页发布日期或更新日期，X 帖采用 UTC。

| Primary source / 原始出处 | Works / 作品 | Full prompt available / 有完整任务原词 | Distinct texts / 不同原词 | Partial / 部分 | Demo or report only / 仅演示或报告 |
|---|---:|---:|---:|---:|---:|
| [OpenAI games](https://openai.com/index/next-generation-game-development/) | 6 | 4 | 5 | 0 | 2 |
| [OpenAI Voyager](https://openai.com/index/voyager/) | 8 | 0 | 0 | 2 | 6 |
| [OpenAI physics](https://openai.com/index/gpt-ada-physics/) | 2 | 0 | 0 | 0 | 2 |
| [Higgsfield guide](https://higgsfield.ai/guides/last-train) | 1 | 0 | 0 | 1 | 0 |
| [X authors and testers](./data/cases.json) | 28 | 4 | 4 | 0 | 24 |
| Total / 合计 | 45 | 8 | 9 | 3 | 34 |

## Reading the prompts · 如何查原词

- **Full** means the complete published text for at least one task. Reference images, input files, runtime settings and other stages may still be missing. No prompt or third-party frame is redistributed. A public link does not establish redistribution rights.
- **完整**指至少一个任务有明确的原始指令文本。复现仍可能需要参考图、输入文件、环境和其他阶段的参数。未确认文字与素材的再分发许可，仅链接原始来源，仓内逐字提示词为 **0**。
- [Four characters](https://openai.com/index/next-generation-game-development/#d-characters) share one modeling instruction. Ferret and Fox each have a separate [motion](https://openai.com/index/next-generation-game-development/#animations) and [effects](https://openai.com/index/next-generation-game-development/#visual-effects) instruction. Select the character tab and expand Prompt. The four published modeling fields have identical SHA-256 hashes. Empty fields add nothing.
- 四个角色共用同一条建模原词，雪貂和狐狸各有动画、特效两条独立原词。切换对应角色后展开 Prompt。另有 [星系](./cases/zoom.md)、[香水](./cases/perfume.md)、[Lumen](./cases/lumen.md)、[运动鞋](./cases/shoe.md) 四条测试者公开的 Arena 原词，按作者标注范围取值。摘要只用于去重，未把对照模型的输出计入。
- Hashes cover UTF-8 task text. X hashes omit the Prompt label, surrounding whitespace, trailing media URL and separate attribution. For games, hashes use the decoded prompt fields as published. The four X entries are the tester’s disclosures. The Arena team did not independently certify the input text here.
- **Partial** covers [redacted developer turns](https://voyager-javascript.openai.chatgpt.site/), piano coaching seen in the video, and examples of downstream production instructions in Last Train. These are excluded from the full count. A narrative description alone counts as undisclosed.
- **部分披露**包括开发记录中的替代标记、钢琴视频中的反馈及影片制作过程中的下游指令片段。未把故事梗概、任务描述或转述改写成原词。

## Search and deduplication · 检索与去重

Discovery is separate from credit. Among the 28 X records, 21 were identified via a public GitHub use-case index and checked against the underlying posts. Direct X searches added seven works. Two robotics leads from Chinese coverage were verified against OpenAI and attributed there. The remaining 15 came from publisher pages. Discussion pages received no authorship credit.

检索覆盖 GPT-Ada、GPT Ada、GPTAda、提示词、实测、プロンプト、프롬프트，组合 Blender、Unreal、Higgsfield、早期访问、作者名和一手制作描述。X 搜索含时间窗、媒体、作者筛选和翻页。Reddit 核对本周帖子、媒体、创作者自述及相关评论线索，未发现可单独计入的新作品。另查阅 OpenAI 系统卡、游戏与物理专题、合作伙伴教程、公开 GitHub 资料及作者演示。

| Decision | Evidence |
|---|---|
| Same game | CRITTERZ footage, partner coverage and platform playthroughs share one entry. Bite Size Town includes the helmet and duck. |
| Same production | [Two similar car clips](./cases/car.md), the tabletop melody reposts, all subway milestones and each character’s variants were grouped conservatively. |
| Separate outputs | The Rust runtime and [the interactive account of its development](./cases/visualizer.md) have different authors and deliverables. Codex serving and Kimi inference target separate workloads. |
| Unconfirmed model | [Rally car](https://x.com/OpenAI/status/2135014455620846027), Mazda aerodynamics and ForecastBench were described as Voyager model experiments. Model identity remains unspecified. |
| Excluded | Remakes made in other models, legacy Ada products, reaction clips, rankings, unsupported access claims and claims of additional unseen Arena examples. |

## Artwork · 图像依据

The cover and three cards are original BeatAPI editorial graphics. They show data from the cases, with no third-party screenshots or game assets. The cover maps file sizes in six directories of OpenAI’s [Apache-2.0 jillclimb source tree](https://github.com/openai/jillclimb/tree/0ebfe1cd020ea3e119eb54b6032e7ad606cece77). Each mark represents a Rust file outside vendor directories. Size or height uses the square root of its byte size relative to the largest file in its panel. Arrangement and colors are illustrative. The repository snapshot includes later engineering work and does not measure model authorship.

封面和三张卡片为 BeatAPI 原创数据图。六屏依次展示 jillclimb、build、willclimb、extensions、bin、tests 目录的 Rust 文件分布。蓝色卡片统计首个目录的 466 个文件。另两张展示四个角色共用建模指令、59 个音符中漏音从 12 个降至 0 个。钢琴图只表达总数，方格位置不表示具体错音。官网、原帖、游戏与论文中的素材权利仍归相应权利人。

## Verification

Run `python3 -B scripts/catalog.py --check` for offline structure, totals, local links, anchors, image hashes and generated-document consistency. Network availability, attribution and permissions require separate review. Use `--write` only to regenerate documents intentionally.
