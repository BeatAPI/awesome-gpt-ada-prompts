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
reports = [r for r in rows if r['status'] == 'report_only']
by_id = {r['id']: r for r in rows}
assert len(rows) == len(by_id) == len(works) + len(reports)
assert {'compression', 'throughput'} <= {r['id'] for r in reports}
assert by_id['train']['downstream'] and by_id['train']['prompt'] == 'none'
assert by_id['mascot']['prompt_source'] != by_id['mascot']['source']
assert 'rally' not in by_id
assert all(r['category'] == 'reports' for r in reports)
assert all(r['category'] != 'reports' for r in works)
sources = {'OpenAI':'openai.com', 'X':'x.com', 'Higgsfield':'higgsfield.ai', 'Ramp Labs':'labs.ramp.com'}
levels, runs, goals, posts = set(), set(), set(), set()
for row in rows:
    assert re.fullmatch(r'[a-z0-9-]+', row['id'])
    assert row['prompt'] in status and row['model'] == 'GPT-Ada' and row['category'] in sections
    assert row['rights'] == 'link-only' and row['copied_prompts'] == []
    assert row['author'] == row['credit']
    assert date.fromisoformat(row['date']) <= date.fromisoformat(row['checked'])
    assert all(row[k] for k in ('author','source','evidence','tools','preview','discovery','license_scope','date_basis'))
    assert all(len(row[k]) == 2 and all(row[k]) for k in ('title','observation'))
    assert set(row['prompt_links']) == set(row['prompt_sha256'])
    assert bool(row['prompt_sha256']) == (row['prompt'] == 'full')
    assert bool(row['prompt_source']) == (row['prompt'] != 'none')
    if row['prompt'] == 'full':
        assert row["prompt_source"] in row["prompt_links"].values()
        assert all(urlsplit(link).hostname == sources[row["origin"]] for link in row["prompt_links"].values())
        if row["origin"] == "X":
            assert row["prompt_source"].split("/")[3] == row["author"].lstrip("@")
        else:
            assert row["origin"] == "OpenAI"
            expected = {"model":"d-characters", "motion":"animations", "effect":"visual-effects"}
            for kind, link in row["prompt_links"].items():
                assert link == row["source"].split("#")[0]+"#"+expected[kind]
    if row["status"] == "report_only":
        assert row["prompt"] == "none" and not row.get("level")
    if row.get("downstream"):
        assert row["prompt"] == "none" and not row["prompt_links"]
    if row['prompt'] != 'none':
        assert row['locator'] and row['status'] == 'work'
    assert all(re.fullmatch('[a-f0-9]{64}', h) for h in row['prompt_sha256'].values())
    assert urlsplit(row['rights_source']).hostname == sources[row['origin']]
    source = row['source']
    for link in [source, row['date_source'], row['rights_source'], *row['related'],
                 *row['prompt_links'].values(), *row.get('downstream',[]), row['prompt_source'] or source]:
        u = urlsplit(link)
        assert u.scheme == 'https' and u.hostname and not u.username
        if u.query:
            assert u.hostname == 'labs.ramp.com' and re.fullmatch(r'run=[\w-]+%2F\d+', u.query)
        if u.hostname == 'x.com' and link != row['rights_source']:
            assert re.fullmatch(r'/[\w]+/status/\d+', u.path)
    assert (row["origin"] == "Ramp Labs") == (row["category"] == "physics")
    if row["category"] == "physics":
        level = row['level']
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
    else:
        assert urlsplit(source).hostname == sources[row['origin']]

def metrics(group):
    hashes = {h for row in group for h in row['prompt_sha256'].values()}
    return [len(group), sum(r['prompt']=='full' for r in group), len(hashes),
            sum(r['prompt']=='partial' for r in group), sum(r['prompt']=='none' for r in group),
            sum(len(r['copied_prompts']) for r in group)]

total, full, unique, partial, none, copies = metrics(works)
assert full + partial + none == total
assert len({by_id[k]['prompt_sha256']['model'] for k in ('ferret','fox','bubble','guardian')}) == 1

def source_notes():
    lines = ['| Source / 来源 | Works / 作品 | Full / 完整 | Unique / 独立原词 | Partial / 部分 | No text / 无原词 | Copied / 复制 |',
             '|---|---:|---:|---:|---:|---:|---:|']
    for label in [*sources, 'Reddit', 'Total / 合计']:
        subset = works if label.startswith('Total') else [r for r in works if r['origin']==label]
        lines.append('| '+label+' | '+' | '.join(map(str,metrics(subset)))+' |')
    return (ROOT/'scripts/sources.md.in').read_text(encoding='utf8').replace('{{TABLE}}','\n'.join(lines))

prompt_names = {'model':['Model','建模'],'motion':['Motion','动画'],'effect':['Effect','特效'],'post':['Post','原帖']}

def documents(lang):
    def tr(en, zh):
        return zh if lang else en
    name = tr('README.md', 'README.zh-CN.md')
    other = tr('README.zh-CN.md','README.md')
    intro = tr(
        f'**{total} works** including {len(levels)} playable physics solutions. {full} works have [complete prompt text](#prompts) at source · {unique} unique instructions · {copies} reproduced.',
        f'**{total} 件作品**，含 {len(levels)} 个可运行的物理关卡解法。{full} 件附[完整原词](#prompts)，去重后 {unique} 条，仓内复制 {copies} 条。')
    note = tr('GPT-Ada is in [invitation-only preview](https://deploymentsafety.openai.com/gpt-ada). BeatAPI does not offer it. Ada outputs text. Tools render the scenes and run the robots.',
              'GPT-Ada 处于[受邀预览](https://deploymentsafety.openai.com/gpt-ada)阶段，BeatAPI 暂未提供。模型输出文本，画面由工具渲染，机器人通过控制系统执行。')
    top = ['[![GPT-Ada · BeatAPI · jillclimb file map](./assets/readme-hero.webp)](https://beatapi.io/)',
           '# Awesome GPT-Ada Prompts', intro, note,
           f'[{tr("简体中文","English")}](./{other}) · [JSON](./data/cases.json) · [{tr("Sources & rights","来源与授权")}](./SOURCES.md) · [OpenAI Voyager](https://openai.com/index/voyager/)',
           ' · '.join(f'[{title[lang]}](#{key})' for key,title in sections.items())]
    def path(row):
        return './cases/'+row['id']+'.md'+tr('#en','#zh')
    top += [tr('The cover visualizes file sizes in jillclimb. Open the source links for original media.',
               '封面展示 jillclimb 文件分布，原作请点来源查看。'),
            '<a id="prompts"></a>\n\n## '+tr('Prompts at source','原词直达')]
    for r in works:
        if r['prompt'] == 'full':
            top.append(f'[{r["title"][lang]}]({path(r)}) · '+' · '.join(
                f'[{prompt_names[key][lang]}]({link})' for key,link in r['prompt_links'].items()))
    top += [tr('Choose the named character on OpenAI and expand Prompt. The four modeling briefs share one text.',
               '在 OpenAI 相应章节选择角色，展开 Prompt。四个角色的建模指令文本相同。')]
    for key, title in sections.items():
        top += [f'<a id="{key}"></a>\n\n## {title[lang]}']
        if key == 'physics':
            top += [tr('Each link opens a different solved layout. Choose Start to run it. Only the level objective is public.',
                       '每个原链打开一个独立通关布局，点 Start 可运行。仅确认关卡目标可见。')]
        if key == 'reports':
            top += [tr('These measurements are excluded from the work and prompt totals.', '以下性能记录均不计入作品与原词数量。')]
        table = [tr('| Project | Original | Prompt |','| 作品 | 原始出处 | 提示词 |'),'|---|---|---|']
        for row in rows:
            if row['category'] == key:
                credit = 'Ramp '+row['level'] if 'level' in row else row['author']
                table.append(f'| [{row["title"][lang]}]({path(row)}) | [{credit}]({row["source"]}) | {status[row["prompt"]][lang]} |')
        top += ['\n'.join(table)]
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
        parts += [f'<a id="{anchor}"></a>\n\n# {row["title"][lang]}',
                  f'[← {sections[row["category"]][lang]}](../{name}#{row["category"]}) · '+tr('[中文](#zh)','[English](#en)'),
                  f'[{row["author"]}]({source}) · {row["date"]} · {row["tools"]}',row['observation'][lang],
                  f'**{tr("Model evidence","模型依据")}** · {row["evidence"]}',
                  tr('**Prompt**','**提示词**')+' · '+(f'[{label}]({row["prompt_source"]})' if row['prompt_source'] else label)]
        parts.append(f'[{row["date_basis"]}]({row["date_source"]}) · [{tr("Rights check","授权依据")}]({row["rights_source"]})')
        if row.get('locator'):
            parts.append(row['locator'][lang])
        if row.get('downstream'):
            parts.append(tr('Downstream tools only','仅下游工具')+' · '+' · '.join(
                f'[{tr("Step","步骤")} {int(url.rsplit("-",1)[1])-1}]({url})' for url in row['downstream']))
        if row['prompt_sha256']:
            parts.append(tr('Published task text','可读任务原词')+' · '+' / '.join(f'[{prompt_names[k][lang]}]({u})' for k,u in row['prompt_links'].items()))
        if row['related']:
            parts.append(' · '.join(f'[{tr("Reference","补充来源")} {j+1}]({url})' for j,url in enumerate(row['related'])))
        parts += [tr('Source links only. Redistribution rights for prompts and media are unconfirmed.',
                     '仅链接原始来源，尚未核实提示词与媒体的转载许可。')+' [ⓘ](../SOURCES.md)',
                  ' · '.join(f'[{r["title"][lang]}](./{r["id"]}.md#{anchor})' for r in siblings)]
    return '\n\n'.join(parts)+'\n'

docs = dict(documents(i) for i in [0,1])
docs['SOURCES.md'] = source_notes()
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
        for href in re.findall(r'\]\(([^)]+)\)', value):
            if href.startswith('https://'):
                continue
            ref, _, anchor = href.partition('#')
            dest = (f.parent / ref).resolve() if ref else f
            assert dest.is_file() and ROOT in dest.parents, href
            if anchor:
                assert f'id="{anchor}"' in dest.read_text(encoding='utf8'), href
    for line in (ROOT/'data/images.sha256').read_text().splitlines():
        digest, path = line.split()
        image = (ROOT/path).read_bytes()
        assert image[8:12] == b'WEBP' and hashlib.sha256(image).hexdigest() == digest
    print(total, 'works,', unique, 'distinct prompts at source,', copies, 'reproduced')
