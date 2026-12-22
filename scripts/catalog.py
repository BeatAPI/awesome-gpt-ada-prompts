"""Render the bilingual index from source records. Default mode never writes."""
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
rows = json.loads((ROOT / 'data/cases.json').read_text(encoding='utf8'))
sections = {
    'graphics': ['3D & art', '三维与绘画'], 'play': ['Games', '游戏'],
    'film': ['Film & motion', '影像与动效'], 'motion': ['Robotics & perception', '机器人与感知'],
    'systems': ['Engineering', '工程'], 'research': ['Research', '研究']}
status = {'full': ['Prompt at source', '原词可读'], 'partial': ['Partial', '部分披露'], 'none': ['Undisclosed', '未披露']}
counts = {k: sum(row['prompt'] == k for row in rows) for k in status}
unique = set(h for row in rows for h in row['prompt_sha256'].values())
assert len(rows) == len(set(row['id'] for row in rows)) == 45
assert counts == {'full': 8, 'partial': 3, 'none': 34} and len(unique) == 9
assert len(set(r['source'] for r in rows if r['source'].startswith('https://x.com/'))) == 28
for row in rows:
    assert row['model'] == 'GPT-Ada' and row['category'] in sections
    assert row['rights'] == 'link-only' and row['copied_prompts'] == []
    assert all(row[k] for k in ('author','date','source','evidence','tools','preview','discovery'))
    assert all(len(row[k]) == 2 and all(row[k]) for k in ('title','observation'))
    assert bool(row['prompt_sha256']) == (row['prompt'] == 'full')
    assert bool(row['prompt_source']) == (row['prompt'] != 'none')
    assert all(re.fullmatch('[a-f0-9]{64}', h) for h in row['prompt_sha256'].values())
    for link in [row['source'], *row['related']]:
        assert link.startswith('https://') and '?' not in link
    if row['source'].startswith('https://x.com/'):
        assert row['source'] == 'https://x.com/'+row['author'][1:]+'/status/'+row['evidence'].split()[-1]

def documents(lang):
    def tr(en, zh):
        return zh if lang else en
    name = tr('README.md', 'README.zh-CN.md')
    other = tr('README.zh-CN.md','README.md')
    intro = tr(
        '**45 projects · 8 with public prompt text · 9 distinct prompts at source · 0 copied here.**',
        '**45 件作品 · 8 件附公开原词 · 9 条不同原词可在出处阅读 · 仓内复制 0 条。**')
    note = tr('GPT-Ada is in [invitation-only preview](https://deploymentsafety.openai.com/gpt-ada). BeatAPI does not offer it. Ada outputs text. Tools render the scenes and run the robots.',
              'GPT-Ada 处于[受邀预览](https://deploymentsafety.openai.com/gpt-ada)阶段，BeatAPI 暂未提供。模型输出文本，画面由工具渲染，机器人通过控制系统执行。')
    top = ['[![GPT-Ada · BeatAPI · jillclimb file map](./assets/readme-hero.webp)](https://beatapi.io/)',
           '# Awesome GPT-Ada Prompts', intro, note,
           f'[{tr("简体中文","English")}](./{other}) · [JSON](./data/cases.json) · [{tr("Sources & rights","来源与授权")}](./SOURCES.md) · [OpenAI Voyager](https://openai.com/index/voyager/)',
           ' · '.join(f'[{title[lang]}](#{key})' for key,title in sections.items())]
    cards = [next(r for r in rows if r['id'] == i) for i in ['ferret','engine','piano']]
    def path(row):
        return './cases/'+row['id']+'.md'+tr('#en','#zh')
    top += ['| '+' | '.join(f'[{r["title"][lang]}]({path(r)})' for r in cards)+' |\n|:---:|:---:|:---:|\n| '+
            ' | '.join(f'[![{r["title"][lang]}](./assets/{r["id"]}.webp)]({path(r)})' for r in cards)+' |',
            tr('Original editorial charts. Open a title for verification notes or follow the source to see the work.',
               '上方为编辑绘制的数据图。点标题读核验记录，点原链看作品。')]
    for key, title in sections.items():
        top += [f'<a id="{key}"></a>\n\n## {title[lang]}']
        table = [tr('| Project | Original | Prompt |','| 作品 | 原始出处 | 提示词 |'),'|---|---|---|']
        for row in rows:
            if row['category'] == key:
                table.append(f'| [{row["title"][lang]}]({path(row)}) | [{row["author"]}]({row["source"]}) | {status[row["prompt"]][lang]} |')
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
        if row['prompt_sha256']:
            parts.append(tr('Published task text','可读任务原词')+' · '+' / '.join(row['prompt_sha256']))
        if row['related']:
            parts.append(' · '.join(f'[{tr("Reference","补充来源")} {j+1}]({url})' for j,url in enumerate(row['related'])))
        parts += [tr('Source links only. Redistribution rights for prompts and media are unconfirmed.',
                     '仅链接原始来源，尚未核实提示词与媒体的转载许可。')+' [ⓘ](../SOURCES.md)',
                  ' · '.join(f'[{r["title"][lang]}](./{r["id"]}.md#{anchor})' for r in siblings)]
    return '\n\n'.join(parts)+'\n'

docs = dict(documents(i) for i in [0,1])
docs.update({'cases/'+row['id']+'.md':detail(i) for i,row in enumerate(rows)})
if sys.argv[1:] == ['--write']:
    for path, value in docs.items():
        (ROOT / path).write_text(value, encoding='utf8')
else:
    assert sys.argv[1:] in ([],['--check'])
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
    print(len(rows), 'works,', len(unique), 'distinct prompts at source, 0 reproduced')
