"""Render the bilingual index from source records. Default mode never writes."""
import hashlib
import json
import re
import sys
from datetime import date
from urllib.parse import urlsplit
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
rows = json.loads((ROOT / 'data/cases.json').read_text(encoding='utf8'))
sections = {
    'graphics': ['3D & art', '三维与绘画'], 'play': ['Games', '游戏'],
    'film': ['Film & motion', '影像与动效'], 'motion': ['Robotics & perception', '机器人与感知'],
    'systems': ['Engineering', '工程'], 'research': ['Research', '研究'],
    'physics': ['Physics layouts', '物理关卡布局'], 'reports': ['Reports only', '评测附录']}
status = {'full': ['Prompt at source', '原词可读'], 'partial': ['Partial', '部分披露'], 'none': ['Undisclosed', '未披露']}
works = [r for r in rows if r['status'] == 'work']
solutions = [r for r in rows if r['status'] == 'benchmark_solution']
entries = works + solutions
reports = [r for r in rows if r['status'] == 'report_only']
by_id = {r['id']: r for r in rows}
assert len(rows) == len(by_id) == len(entries) + len(reports)
assert {'compression', 'throughput'} <= {r['id'] for r in reports}
assert by_id['train']['downstream'] and by_id['train']['prompt'] == 'none'
assert by_id['mascot']['source'] == 'https://x.com/chetaslua/status/2135067930169917723'
assert by_id['mascot']['prompt_source'] == 'https://x.com/chetaslua/status/2135067933361701347'
assert by_id['mascot']['prompt_links'] == {'reply': by_id['mascot']['prompt_source']}
assert '弩击落半身像' in by_id['ramp-05-1']['observation'][1]
assert '“Starting from scratch”章节' in by_id['engine']['locator'][1]
assert 'rally' not in by_id
assert all(r['category'] == 'reports' for r in reports)
assert all(r['category'] != 'reports' for r in works)
sources = {'OpenAI':'openai.com', 'X':'x.com',  'Ramp Labs':'labs.ramp.com'}
previews = ['fox', 'tree-island', 'guardian', 'ferret', 'hollow-oath', 'salt-and-bell',
            'football-tactics', 'bubble', 'indo-gp']

levels, runs, goals, posts = set(), set(), set(), set()
for row in rows:
    assert re.fullmatch(r'[a-z0-9-]+', row['id'])
    assert row['prompt'] in status and row['model'] == 'GPT-Ada' and row['category'] in sections
    assert row['rights'] == ('editorial-still' if row['id'] in previews else 'link-only') and row['copied_prompts'] == []
    assert row['author'] == row['credit']
    assert date.fromisoformat(row['date']) <= date.fromisoformat(row['checked'])
    assert all(row[k] for k in ('author','source','evidence','tools','preview','discovery','license_scope','date_basis'))
    assert all(len(row[k]) == 2 and all(row[k]) for k in ('title','observation'))
    assert set(row['prompt_links']) == set(row['prompt_sha256'])
    assert bool(row['prompt_sha256']) == (row['prompt'] == 'full')
    assert bool(row['prompt_source']) == (row['prompt'] != 'none')
    if row['prompt'] == 'full':
        assert row["prompt_source"] in row["prompt_links"].values()
        if row['origin'] != 'Higgsfield':
            assert all(urlsplit(link).hostname == sources[row["origin"]] for link in row["prompt_links"].values())
        if row["origin"] == "X":
            assert row["prompt_source"].split("/")[3] == row["author"].lstrip("@")
        elif row["origin"] == "Higgsfield":
            assert row["id"] == "car" and row["source"] == "./SOURCES.md#guide-tokyo-night"
            assert row["prompt_links"] == {key: row["source"] + "-step-" + step
                                           for key, step in (("drift","4"), ("render","7"))}
            assert len(set(row['prompt_sha256'].values())) == 2
        elif row["id"] == "salt-and-bell":
            assert row["origin"] == "OpenAI"
            assert row["source"] == "https://openai.com/index/animating-worlds/#making-a-scene-your-own"
            assert row["prompt_links"] == {f"edit-{i:02}": row["source"] for i in range(1,12)}
            assert len(set(row["prompt_sha256"].values())) == 11
        else:
            assert row["origin"] == "OpenAI"
            expected = {"model":"d-characters", "motion":"animations", "effect":"visual-effects"}
            for kind, link in row["prompt_links"].items():
                assert link == row["source"].split("#")[0]+"#"+expected[kind]
    if row["status"] == "report_only":
        assert row["prompt"] == "none" and not row.get("level")
    if row['id'] in ('east-reach', 'riptide'):
        assert row['prompt'] == 'partial' and row['origin'] == 'Higgsfield'
        assert row['source'] == './SOURCES.md#guide-' + row['id']
        end = 10 if row['id'] == 'riptide' else 9
        assert row['guide_sections'] == [row['source'] + '-step-' + str(i) for i in range(3, end + 1)]
        assert row['prompt_source'] == row['guide_sections'][0]
    else:
        assert 'guide_sections' not in row
    if row.get("downstream"):
        assert row["prompt"] == "none" and not row["prompt_links"]
    if row['prompt'] != 'none':
        assert row['locator'] and row['status'] == 'work'
    assert all(re.fullmatch('[a-f0-9]{64}', h) for h in row['prompt_sha256'].values())
    if row['origin'] == 'Higgsfield':
        assert row['source'] == './SOURCES.md#guide-' + {'train':'last-train','car':'tokyo-night'}.get(row['id'],row['id'])
        assert row['date_source'] == row['source'] and row['rights_source'] == './SOURCES.md#guide-terms'
    else:
        assert urlsplit(row['rights_source']).hostname == sources[row['origin']]
    source = row['source']
    for link in [source, row['date_source'], row['rights_source'], *row['related'],
                 *row['prompt_links'].values(), *row.get('downstream',[]), *row.get('guide_sections',[]), row['prompt_source'] or source]:
        if link.startswith('./SOURCES.md#guide-'):
            assert row['origin'] == 'Higgsfield'
            assert link in (source, row['rights_source']) or re.fullmatch(re.escape(source) + r'-step-\d+', link)
            continue
        u = urlsplit(link)
        assert u.scheme == 'https' and u.hostname and not u.username
        if u.query:
            assert u.hostname == 'labs.ramp.com' and re.fullmatch(r'run=[\w-]+%2F\d+', u.query)
        if u.hostname == 'x.com' and link != row['rights_source']:
            assert re.fullmatch(r'/[\w]+/status/\d+', u.path)
    assert (row["origin"] == "Ramp Labs") == (row["category"] == "physics")
    assert (row['status'] == 'benchmark_solution') == (row['category'] == 'physics')
    if row['status'] == 'work':
        assert row['project_id'] == row['id'] and row['id'] != 'ramp-physics'
        assert 'level' not in row
    elif row['status'] == 'report_only':
        assert row['project_id'] is None
    if row["category"] == "physics":
        assert row['project_id'] == 'ramp-physics'
        level = row['level']
        assert row['id'] == 'ramp-' + level.replace(':', '-')
        run = urlsplit(source).query
        assert row['origin'] == 'Ramp Labs' and row['prompt'] == 'none'
        assert source.startswith('https://labs.ramp.com/physics/'+level+'?run=')
        assert level not in levels and run not in runs and row['objective_sha256'] not in goals
        assert re.fullmatch('[a-f0-9]{64}', row['objective_sha256'])
        assert 1 <= row['attempt'] <= 10 and level in row['evidence']
        levels.add(level)
        runs.add(run)
        goals.add(row['objective_sha256'])
    elif source.startswith('https://x.com/'):
        assert source not in posts
        posts.add(source)
        assert source.split('/')[3] == row['author'].lstrip('@')
        assert source.split('/')[-1] in row['evidence']
    elif row['origin'] != 'Higgsfield':
        assert urlsplit(source).hostname == sources[row['origin']]

def metrics(group):
    hashes = {h for row in group for h in row['prompt_sha256'].values()}
    counts = {k: sum(r['prompt'] == k for r in group) for k in status}
    assert sum(counts.values()) == len(group)
    return dict(total=len(group), full=counts['full'], unique=len(hashes),
                partial=counts['partial'], none=counts['none'],
                copied=sum(len(r['copied_prompts']) for r in group))

# Solutions share one project and have no verified input text.
benchmarks = {r['project_id'] for r in solutions}
assert benchmarks == {'ramp-physics'}
projects = list({r['project_id']: r for r in entries}.values())
assert len(projects) == len(works) + len(benchmarks)
assert len(entries) == len(works) + len(levels)
project_stats, index_stats = metrics(projects), metrics(entries)
for key in ('full', 'unique', 'partial', 'copied'):
    assert project_stats[key] == index_stats[key]
assert len({by_id[k]['prompt_sha256']['model'] for k in ('ferret','fox','bubble','guardian')}) == 1
total, full, unique, partial, none, copies = (project_stats[k] for k in ('total','full','unique','partial','none','copied'))
index_none = index_stats['none']
summary = dict(works_and_research_cases=len(works), benchmark_projects=len(benchmarks),
               level_solutions=len(solutions), projects=project_stats, index_entries=index_stats,
               reports_excluded=len(reports))
about = (f'GPT-Ada Prompts & Examples by BeatAPI. Explore {total} projects in game development, 3D animation, robotics and research. '
         f'Find {unique} distinct task prompts at their sources, with bilingual notes and creator credits. Invitation-only preview. BeatAPI does not offer GPT-Ada.')
assert len(about) <= 350

def source_notes():
    lines = ['| Source / 来源 | Projects / 项目 | Index entries / 索引项 | Full / 完整 | Unique / 独立原词 | Partial / 部分 | No prompt (projects) / 无原词项目 | No prompt (entries) / 无原词索引项 | Copied / 复制 |',
             '|---|---:|---:|---:|---:|---:|---:|---:|---:|']
    for label in [*sources, 'Higgsfield', 'Total / 合计']:
        def subset(group):
            return metrics([r for r in group if label.startswith('Total') or r['origin']==label])
        p, e = subset(projects), subset(entries)
        values = [p['total'], e['total'], p['full'], p['unique'], p['partial'], p['none'], e['none'], p['copied']]
        lines.append('| '+label+' | '+' | '.join(map(str,values))+' |')
    counts = (f'{len(works)} works and research cases plus {len(benchmarks)} Ramp benchmark give **{total} projects**. '
              f'Indexing its {len(levels)} level solutions separately gives **{len(entries)} index entries**.\n\n'
              f'{len(works)} 件作品与研究案例，另有 {len(benchmarks)} 个 Ramp 评测项目，共 **{total} 个项目**。'
              f'将该评测的 {len(levels)} 个独立关卡解法分别列出，共 **{len(entries)} 个索引项**。')
    template = (ROOT/'scripts/sources.md.in').read_text(encoding='utf8')
    return template.replace('{{COUNTS}}', counts).replace('{{TABLE}}','\n'.join(lines))

prompt_names = {'drift':['Final drift','漂移调整'],'render':['Re-render','重新渲染'],'model':['Model','建模'],'motion':['Motion','动画'],'effect':['Effect','特效'],'post':['Post','原帖'],'reply':['Author reply','作者回复']}

def prompt_refs(row, lang):
    if row["id"] == "salt-and-bell":
        label = ["11 follow-up prompts", "11 条后续编辑指令"][lang]
        return [f'[{label}]({row["prompt_source"]})']
    return [f'[{prompt_names[k][lang]}]({u})' for k,u in row["prompt_links"].items()]

def documents(lang):
    def tr(en, zh):
        return zh if lang else en
    def path(row):
        return './cases/'+row['id']+'.md'+tr('#en','#zh')
    name = tr('README.md', 'README.zh-CN.md')
    other = tr('README.zh-CN.md','README.md')
    hero = tr('GPT-Ada prompts and examples · six project previews', 'GPT-Ada 提示词与案例 · 六幅作品预览')
    nav = ' · '.join(f'[{title[lang]}](#{key})' for key,title in sections.items())
    if not lang:
        nav = nav.replace('Reports only','Reports').replace('Robotics & perception','Robotics').replace('Physics layouts','Physics')
    top = [
        f'<p align="center"><a href="https://beatapi.io/"><img src="./assets/readme-hero.webp" alt="{hero}" width="100%" /></a></p>',
        '# '+tr('GPT-Ada Prompts & Examples','GPT-Ada Prompts · 提示词与作品集'),
        f'**[{tr("简体中文","English")}](./{other})** · `{total} {tr("projects","个项目")}` · `{unique} {tr("distinct prompts","条去重原词")}` · [BeatAPI](https://beatapi.io/) · [{tr("BeatAPI docs","BeatAPI 文档")}](https://beatapi.io/docs) · [JSON](./data/cases.json)',
        tr('Explore character rigs, racing physics and scene edits. GPT-Ada is in [invitation-only preview](https://deploymentsafety.openai.com/gpt-ada). BeatAPI does not offer the GPT-Ada API.',
           '查看角色绑定、赛车物理和场景编辑实例。GPT-Ada 处于[受邀预览](https://deploymentsafety.openai.com/gpt-ada)阶段，BeatAPI 暂未提供 GPT-Ada API。'),
        tr('**[Original prompts](#prompts)** · [Partial prompts](#partial) · [Credits](./SOURCES.md)',
           '**[完整任务原词](#prompts)** · [部分披露](#partial) · [出处与署名](./SOURCES.md)'),
        nav]
    grid = ['<table>']
    for offset in range(0, len(previews), 3):
        grid.append('<tr>')
        for key in previews[offset:offset+3]:
            row = by_id[key]
            title = tr('The Carry · Salt and Bell','The Carry · 场景编辑') if key == 'salt-and-bell' else row['title'][lang]
            grid.append(f'<td width="33%" valign="top"><a href="{path(row)}"><img src="./assets/previews/{key}.webp" alt="{title}" width="100%" /><br /><strong>{title}</strong></a><br /><sub>{row["author"]} · {status[row["prompt"]][lang]}</sub></td>')
        grid.append('</tr>')
    grid.append('</table>')
    top += ['\n'.join(grid),
        '<a id="prompts"></a>\n\n## '+tr('Original GPT-Ada prompts by task','按任务查看 GPT-Ada 提示词'),
        tr(f'{full} projects have {unique} distinct published instructions. For the four OpenAI characters, select the character and expand **Prompt**. They share one modeling instruction. The Carry lists follow-up edits only.',
           f'{full} 个项目公开了 {unique} 条不同的任务指令。在 OpenAI 页面选择角色并展开 **Prompt**，四个角色共用一条建模指令。《The Carry》仅列出后续编辑指令。')]
    for disclosure in ('full','partial'):
        if disclosure == 'partial':
            top.append('<a id="partial"></a>\n\n## '+tr('Partial prompts and edited logs','提示词片段与编辑过的记录'))
        table = [tr('| Project | Author | Where to look |','| 项目 | 作者 | 原词位置 |'),'|---|---|---|']
        for r in works:
            if r['prompt'] != disclosure:
                continue
            links = prompt_refs(r,lang) if disclosure == 'full' else [f'[{tr("Excerpt","片段")}]({r["prompt_source"]})']
            if r['origin'] == 'Higgsfield':
                links = [f'[{tr("Guide citation","指南索引")}]({r["source"]})']
            table.append(f'| [{r["title"][lang]}]({path(r)}) | {r["author"]} | {" · ".join(links)} |')
        top.append('\n'.join(table))
    top += [tr('## Demos and research by category', '## 按分类查看演示和研究'),
            tr(f'The tables below include all {total} projects. For {none} of them the authors have not published a verifiable prompt. No prompt text is copied here.',
               f'下表按类别收录全部 {total} 个项目，其中 {none} 个项目尚未找到可核验的原词。仓内不复制原词。')]
    for key, title in sections.items():
        top += [f'<a id="{key}"></a>\n\n## {title[lang]}']
        if key == 'physics':
            top += [tr(
                f'The [Ramp benchmark](https://labs.ramp.com/physics#setup) counts once. Listing its {len(levels)} layouts separately gives {len(entries)} index entries across this catalog, {index_none} without published prompts. Open a layout and select Start. The visible goal alone does not establish the model input.',
                f'[Ramp 评测](https://labs.ramp.com/physics#setup)只计一个项目。将 {len(levels)} 个关卡解法分别列出后，全库共有 {len(entries)} 个索引项，其中 {index_none} 项无原词。打开布局，点击 Start 即可回放。关卡目标无法证明模型实际收到的指令。')]
        if key == 'reports':
            top += [tr('These measurements are excluded from project, index and prompt totals.', '以下性能记录均不计入项目、索引与原词数量。')]
        column = {'physics': ['Level solution','关卡解法'], 'reports': ['Report','报告']}.get(key, ['Work or study','作品或研究案例'])
        table = [f'| {column[lang]} | '+tr('Original | Prompt |','原始出处 | 提示词 |'),'|---|---|---|']
        for row in rows:
            if row['category'] == key:
                credit = 'Ramp '+row['level'] if 'level' in row else row['author']
                if row['origin'] == 'Higgsfield':
                    credit += tr(' · Guide citation',' · 指南索引')
                table.append(f'| [{row["title"][lang]}]({path(row)}) | [{credit}]({row["source"]}) | {status[row["prompt"]][lang]} |')
        top += ['\n'.join(table)]
    top.append(tr('Curated from public posts and research pages. All works belong to their creators. See [sources, credits and removal requests](./SOURCES.md).',
                  '本库汇总全网公开原帖与研究资料，作品归原作者所有。详见[出处、署名及移除方式](./SOURCES.md)。'))
    top += [tr('## Other collections','## 其他画廊'),
            tr('Separate models, outside this count.','以下均为其他模型，未计入本库。')+
            ' [GPT-6.3 Astra](https://github.com/BeatAPI/awesome-gpt-6-3-astra-prompts) · [Claude Opus 5.6](https://github.com/BeatAPI/awesome-opus-5-6-videos)']
    return name, '\n\n'.join(top)+'\n'

def detail(i):
    row = rows[i]
    parts = []
    for lang in [0,1]:
        def tr(en,zh):
            return zh if lang else en
        name = tr('README.md','README.zh-CN.md')
        anchor = tr('en','zh')
        source = row['source']
        siblings = [rows[(i+d)%len(rows)] for d in [-1,1]]
        label = status[row['prompt']][lang]
        if row['origin'] == 'Higgsfield' and row['prompt_source']:
            label = tr('Guide citation','指南索引')
        if 'reply' in row['prompt_links']:
            label = prompt_names['reply'][lang]
        parts += [f'<a id="{anchor}"></a>\n\n# {row["title"][lang]}',
                  f'[← {sections[row["category"]][lang]}](../{name}#{row["category"]}) · '+tr('[中文](#zh)','[English](#en)'),
                  f'[{row["author"]}]({source}) · {row["date"]} · {row["tools"]}',row['observation'][lang],
                  f'**{tr("Model evidence","模型依据")}** · {row["evidence"]}',
                  tr('**Prompt**','**提示词**')+' · '+(f'[{label}]({row["prompt_source"]})' if row['prompt_source'] else label)]
        parts.append(f'[{row["date_basis"]}]({row["date_source"]}) · [{tr("Rights check","权利核查来源")}]({row["rights_source"]})')
        if row.get('locator'):
            parts.append(row['locator'][lang])
        if row.get('guide_sections'):
            stage = tr('Stage','阶段') if row['id']=='riptide' else tr('Step','步骤')
            offset = 1 if row['id']=='riptide' else 2
            parts.append(tr('Guide excerpts','指南片段')+' · '+' · '.join(
                f'[{stage} {int(url.rsplit("-",1)[1])-offset}]({url})' for url in row['guide_sections']))
        if row.get('downstream'):
            parts.append(tr('Downstream tools only','仅下游工具')+' · '+' · '.join(
                f'[{tr("Step","步骤")} {int(url.rsplit("-",1)[1])-1}]({url})' for url in row['downstream']))
        if row['prompt_sha256'] and 'reply' not in row['prompt_links'] and row['id'] != 'salt-and-bell':
            parts.append((tr('Guide steps','指南步骤') if row['origin'] == 'Higgsfield' else tr('Published task text','可读任务原词'))+' · '+' / '.join(prompt_refs(row, lang)))
        if row['related']:
            parts.append(' · '.join(f'[{tr("Reference","补充来源")} {j+1}]({url})' for j,url in enumerate(row['related'])))
        if row['id'] in previews:
            parts.append(tr('Editorial still in the gallery. See [credits and removal requests](../SOURCES.md).',
                            '画廊使用一张作品预览。详见[署名和移除方式](../SOURCES.md)。'))
        elif row['origin'] == 'Higgsfield':
            parts.append(tr('Look up the original guide by title and step. See [sources](../SOURCES.md).',
                            '请按篇名和步骤查阅原指南，详见[来源说明](../SOURCES.md)。'))
        else:
            parts.append(tr('Source links only. Redistribution rights for prompts and media are unconfirmed.',
                     '仅链接原始来源，尚未核实提示词与媒体的转载许可。')+' [ⓘ](../SOURCES.md)')
        parts += [' · '.join(f'[{r["title"][lang]}](./{r["id"]}.md#{anchor})' for r in siblings)]
    return '\n\n'.join(parts).replace('](./SOURCES.md#guide-', '](../SOURCES.md#guide-')+'\n'

docs = dict(documents(i) for i in [0,1])
docs['SOURCES.md'] = source_notes()
docs['data/summary.json'] = json.dumps(summary, ensure_ascii=False, indent=2)+'\n'
docs['data/about.txt'] = about+'\n'
docs.update({'cases/'+row['id']+'.md':detail(i) for i,row in enumerate(rows)})
if sys.argv[1:] == ['--write']:
    for path, value in docs.items():
        (ROOT / path).write_text(value, encoding='utf8')
else:
    assert sys.argv[1:] in ([],['--check'])
    assert {p.stem for p in (ROOT/'cases').glob('*.md')} == set(by_id)
    for path, value in docs.items():
        f = ROOT / path
        assert f.read_text(encoding='utf8') == value, path
        hrefs = re.findall(r'\]\(([^)]+)\)', value)
        if path.startswith('README'):
            assert value.count('<td ') == len(previews) == 9
            assert value.count('<img ') == 10
            hrefs.extend(re.findall(r'(?:src|href)="([^"]+)"', value))
        for href in hrefs:
            if href.startswith('https://'):
                continue
            ref, _, anchor = href.partition('#')
            dest = (f.parent / ref).resolve() if ref else f
            assert dest.is_file() and ROOT in dest.parents, href
            if anchor:
                assert f'id="{anchor}"' in dest.read_text(encoding='utf8'), href
    manifest = (ROOT/'data/images.sha256').read_text().splitlines()
    assert {line.split()[1] for line in manifest} == {'assets/readme-hero.webp'} | {f'assets/previews/{k}.webp' for k in previews}
    for line in manifest:
        digest, path = line.split()
        image = (ROOT/path).read_bytes()
        assert image[8:12] == b'WEBP' and hashlib.sha256(image).hexdigest() == digest
    print(about)
