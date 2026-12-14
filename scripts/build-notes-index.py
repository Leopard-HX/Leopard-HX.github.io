#!/usr/bin/env python3
"""生成 /notes/ 索引页的数据：_data/notes_index.json

由 .github/workflows/sync-notes.yml 在 convert-wikilinks.sh 之后运行，本地也可以手动跑：

    python3 scripts/build-notes-index.py                    # 只读 notes/
    python3 scripts/build-notes-index.py --vault .vault      # 另从 vault 的 LaTeXML HTML 补英文题名

归类全部在这里算好，_pages/notes.html 只负责渲染（Liquid 没有数组 push、去重这些，
以前在模板里硬凑，现在挪到 Python）：

- 研究目录：notes/ 下含有「<主题>/总览-*.md」的顶级文件夹（目前只有一个）。它下面的
  每个子文件夹是一个主题，主题首页是「总览-*.md」，简介取总览正文的第一句。
- 论文：主题里的每个 arXiv-<编号>v<版本>/ 目录算一篇，渲染成一行：编号、中文短题、英文原题，
  以及备注 / 译文 / 总结 / PDF 等入口。
    中文短题依次取：总览表格「主题与笔记」列的链接文字 → 「### … `arXiv-编号` — 描述」小节标题
                    → 主要笔记的标题。
    英文原题依次取：笔记里的「标题：…」行 → 总览表格的「标题」「文献」列
                    → vault 里同目录 LaTeXML HTML 的 <title>（需要 --vault）。
  两者都能在 _data/notes_folders.yml 的 papers 里按编号覆盖（覆盖在 Liquid 里做）。
- 其余笔记按文件名前缀（备注- / 计算- / 调研- …）打类型标签；同一子文件夹里有两篇以上时
  显示成一个小分组。
- 插图、参考文献等其余 PDF 收进主题末尾的附件；名字以「备份」开头的目录不列出。
- 研究目录根部的笔记（问答记录）放在主题上方；其它顶级文件夹和根目录笔记归入 Other。

输出是确定性的（固定排序、固定缩进），内容没变时同步任务不会产生多余的提交。
"""
import argparse
import glob
import html
import json
import os
import re
import sys
from urllib.parse import quote

# ---------------------------------------------------------------- 配置

# 文件名前缀 → 类型（内部用中文键做判断和排序）
PREFIX_KIND = {
    '总览': '总览', '备注': '备注', '译文': '译文', '总结': '总结',
    '导读': '导读', '解读': '导读', '审稿': '审稿', '审稿意见': '审稿',
    '计算': '计算', '验证计算': '计算', '结果': '计算',
    '调研': '调研', '调查报告': '调研', '课程报告': '报告', '讲稿': '讲稿',
}
# 页面上显示的标签（界面是英文）；空串 = 不显示标签
KIND_LABEL = {
    '总览': 'Overview', '导读': 'Guide', '备注': 'Notes', '总结': 'Summary', '译文': 'Translation',
    '审稿': 'Review', '计算': 'Calc', '调研': 'Survey', '报告': 'Report', '讲稿': 'Lecture',
    '问答': 'Q&A', '笔记': '',
}
KIND_ORDER = ['总览', '导读', '备注', '总结', '译文', '审稿', '计算', '调研', '报告', '讲稿', '问答', '笔记']
# 论文行的标题链接指向哪篇笔记：按这个顺序取第一个存在的类型
PRIMARY_ORDER = ['备注', '总结', '导读', '译文', '审稿']

# Jekyll 生成页面 URL 时保留不转义的字符（Addressable 的 PATH 字符类）
URL_SAFE = "/:@!$&'()*+,;=-._~"

CJK = '[⺀-⿟぀-ヿ㄀-ㄯ㈀-㋿㐀-䶿一-鿿豈-﫿]'
ID_RE = r'(\d{4}\.\d{4,5}|[a-z\-]+(?:\.[A-Z]{2})?/?\d{7})'


# ---------------------------------------------------------------- 小工具

def pangu(s):
    """中英文之间补空格：准正规模QNM → 准正规模 QNM。"""
    s = re.sub('(' + CJK + ')([A-Za-z0-9])', r'\1 \2', s)
    return re.sub('([A-Za-z0-9])(' + CJK + ')', r'\1 \2', s)


def strip_md(s):
    s = re.sub(r'\*\*([^*]+)\*\*', r'\1', s)
    s = re.sub(r'(?<!\w)\*([^*]+)\*(?!\w)', r'\1', s)
    s = re.sub(r'`([^`]+)`', r'\1', s)
    s = re.sub(r'\[([^\]]+)\]\([^)]*\)', r'\1', s)
    return s.strip()


def read_note(path):
    """返回 (front matter 字典, 正文)。只解析 convert-wikilinks.sh 写的那种「键: 值」单行格式。"""
    with open(path, encoding='utf-8') as f:
        txt = f.read()
    fm, body = {}, txt
    if txt.startswith('---'):
        end = txt.find('\n---', 3)
        if end > 0:
            for line in txt[3:end].splitlines():
                m = re.match(r'^(\w+):\s*(.*)$', line)
                if m:
                    v = m.group(2).strip()
                    if len(v) >= 2 and v[0] == v[-1] and v[0] in '"\'':
                        v = v[1:-1].replace('\\"', '"')
                    fm[m.group(1)] = v
            body = txt[end + 4:]
    return fm, body


def canon(name):
    """'arXiv-gr-qc0611004v1' / 'gr-qc/0611004v1' → ('gr-qc0611004', 'v1')。"""
    s = re.sub(r'^arXiv[-:]?', '', name).rstrip('/')
    m = re.match(r'^(.*?)(v\d+)?$', s)
    return m.group(1).replace('/', ''), (m.group(2) or '')


def display_id(key):
    """旧格式编号补回斜杠：gr-qc0611004 → gr-qc/0611004。"""
    m = re.match(r'^([a-z\-]+(?:\.[A-Z]{2})?)(\d{7})$', key)
    return m.group(1) + '/' + m.group(2) if m else key


def id_sort_key(key):
    m = re.match(r'^(\d{2})(\d{2})\.(\d+)$', key) or re.match(r'^[a-zA-Z.\-]+(\d{2})(\d{2})(\d{3})$', key)
    if not m:
        return (0, 0, 0)
    yy, mm, n = int(m.group(1)), int(m.group(2)), int(m.group(3))
    return (1900 + yy if yy > 90 else 2000 + yy, mm, n)


def kind_of(base, reldir):
    if base == '问答记录':
        return '问答'
    head = base.split('-', 1)[0]
    if head in PREFIX_KIND:
        return PREFIX_KIND[head]
    if re.search(r'推导|完整计算|可核验', base + '/' + reldir):
        return '计算'
    return '笔记'


def clean_title(t):
    """去掉标题开头和类型重复的前缀：「备注：xxx」→「xxx」。"""
    t = strip_md(t)
    m = re.match(r'^([^：:]{1,8})[：:]\s*(.+)$', t)
    if m and re.search(r'备注|总结|总览|计算|讲稿|审稿|导读|解读|译文|调研|结果|报告', m.group(1)):
        t = m.group(2)
    return t.strip()


def page_url(rel, fm):
    """笔记页 URL（站点根相对）。规则与 Jekyll 一致：/notes/<目录>/<文件名>/。"""
    if fm.get('permalink'):
        return fm['permalink']
    return '/notes/' + quote(rel[:-3], safe=URL_SAFE) + '/'


def file_url(rel):
    return '/notes/' + quote(rel, safe=URL_SAFE)


# ---------------------------------------------------------------- 主流程

def build(notes_dir, vault_dir):
    md_files, pdf_files = [], []
    for dp, dn, fn in os.walk(notes_dir):
        dn.sort()
        for f in sorted(fn):
            rel = os.path.relpath(os.path.join(dp, f), notes_dir).replace(os.sep, '/')
            if f.endswith('.md'):
                md_files.append(rel)
            elif f.lower().endswith('.pdf'):
                pdf_files.append(rel)

    tops = sorted({r.split('/')[0] for r in md_files if '/' in r})
    roots = [t for t in tops if glob.glob(os.path.join(glob.escape(os.path.join(notes_dir, t)), '*', '总览-*.md'))]

    notes = []
    for rel in md_files:
        fm, body = read_note(os.path.join(notes_dir, rel))
        base = os.path.basename(rel)[:-3]
        raw = strip_md(fm.get('title') or base)
        notes.append({'rel': rel, 'parts': rel.split('/'), 'base': base, 'body': body,
                      'url': page_url(rel, fm), 'raw': raw, 'title': clean_title(raw)})

    # ---- 英文原题 / 中文短题
    en_titles, descriptors = {}, {}

    def set_once(d, k, v):
        if k and v and k not in d:
            d[k] = v

    title_line = re.compile(r'^\s*[-*]\s*(?:\*\*)?(?:英文)?标题(?:\*\*)?\s*[：:]\s*(.+?)\s*$')
    head_re = re.compile(r'^(#{1,6})\s+(.*)$')
    head_id = re.compile(r'arXiv[-:]\s*' + ID_RE + r'(v\d+)?')
    row_id = re.compile(r'^`?(?:arXiv-)?' + ID_RE + r'(v\d+)?/?`?$')
    sep_re = re.compile(r'^\|\s*:?-{3,}')

    for n in notes:
        folder_id = next((canon(p)[0] for p in n['parts'][:-1] if p.startswith('arXiv-')), None)
        ctx, ctx_level, header = folder_id, 0, None
        lines = n['body'].splitlines()
        for i, line in enumerate(lines):
            h = head_re.match(line)
            if h:
                level, text = len(h.group(1)), h.group(2)
                hid = head_id.search(text)
                if hid:
                    ctx, ctx_level = canon(hid.group(1))[0], level
                    parts = re.split(r'\s+[—–-]{1,2}\s+', strip_md(text), maxsplit=1)
                    if len(parts) == 2:
                        set_once(descriptors, ctx, parts[1].strip())
                elif ctx_level and level <= ctx_level:
                    ctx, ctx_level = folder_id, 0
                header = None
                continue
            t = title_line.match(line)
            if t and ctx:
                set_once(en_titles, ctx, re.sub(r'（[^（）]*）\s*$', '', strip_md(t.group(1))).strip())
            if line.startswith('|'):
                if i + 1 < len(lines) and sep_re.match(lines[i + 1]):
                    header = [c.strip() for c in line.strip().strip('|').split('|')]
                    continue
                if header and not sep_re.match(line):
                    cells = [c.strip() for c in line.strip().strip('|').split('|')]
                    rid = next((canon(m.group(1))[0] for m in (row_id.match(c) for c in cells) if m), None)
                    if rid:
                        row = dict(zip(header, cells))
                        if row.get('标题'):
                            set_once(en_titles, rid, strip_md(row['标题']))
                        m = re.search(r'(?<!\*)\*([^*]+)\*(?!\*)', row.get('文献', ''))
                        if m:
                            set_once(en_titles, rid, m.group(1).strip())
                        m = re.match(r'^\[([^\]]+)\]', row.get('主题与笔记', ''))
                        if m:
                            set_once(descriptors, rid, m.group(1).strip())
            else:
                header = None

    if vault_dir:
        for root in roots:
            pattern = os.path.join(glob.escape(vault_dir), '**', glob.escape(root), '*', 'arXiv-*', '*.html')
            for hp in sorted(glob.glob(pattern, recursive=True)):
                key = canon(os.path.basename(os.path.dirname(hp)))[0]
                with open(hp, encoding='utf-8', errors='replace') as f:
                    m = re.search(r'<title>([^<]+)</title>', f.read(200000))
                if m:
                    set_once(en_titles, key, html.unescape(re.sub(r'\s+', ' ', m.group(1))).strip())

    # ---- 组装
    def note_out(n, kind):
        label = KIND_LABEL[kind]
        return {'url': n['url'], 'title': n['title'], 'full': n['raw'], 'kind': label,
                'k': ' '.join(x for x in (n['raw'], n['base'], kind, label) if x)}

    def grouped(items):
        """[(sub, note_out)] → 平铺列表；同一子文件夹里两篇以上的收成 {group, notes}。"""
        out, i = [], 0
        while i < len(items):
            j = i
            while j < len(items) and items[j][0] == items[i][0]:
                j += 1
            run = [x[1] for x in items[i:j]]
            if items[i][0] and len(run) > 1:
                out.append({'group': pangu(items[i][0]), 'notes': run})
            else:
                out.extend(run)
            i = j
        return out

    topics, used = [], set()
    for root in roots:
        topic_dirs = sorted({n['parts'][1] for n in notes if n['parts'][0] == root and len(n['parts']) > 2})
        for td in topic_dirs:
            tn = [n for n in notes if n['parts'][0] == root and len(n['parts']) > 2 and n['parts'][1] == td]
            tp = [p for p in pdf_files if p.split('/')[0] == root and len(p.split('/')) > 2 and p.split('/')[1] == td]
            used.update(n['rel'] for n in tn)
            overview = next((n for n in tn if len(n['parts']) == 3 and n['base'].startswith('总览-')), None)
            desc = ''
            if overview:
                paras = [b.strip() for b in re.split(r'\n\s*\n', overview['body']) if b.strip()]
                first = next((b for b in paras if not re.match(r'^(#|\||>|-|\*|!|\$\$|<)', b)), '')
                desc = strip_md(first.split('\n')[0])
                if '。' in desc:
                    desc = desc.split('。')[0] + '。'
                desc = re.sub(r'^本目录收录', '', desc)

            papers, standalone, attach = {}, [], {}
            for n in tn:
                if n is overview:
                    continue
                inner = n['parts'][2:]
                pid = next((p for p in inner[:-1] if p.startswith('arXiv-')), None)
                if pid:
                    papers.setdefault(pid, {'notes': [], 'pdf': ''})['notes'].append(n)
                else:
                    sub = inner[0] if len(inner) > 1 else ''
                    standalone.append((sub, kind_of(n['base'], '/'.join(inner[:-1])), n))
            for p in tp:
                inner = p.split('/')[2:]
                if any(x.startswith('备份') for x in inner):
                    continue
                name = os.path.basename(p)
                pid = next((x for x in inner[:-1] if x.startswith('arXiv-')), None)
                if pid:
                    key = canon(pid)[0]
                    entry = papers.setdefault(pid, {'notes': [], 'pdf': ''})
                    where = '/'.join(inner[inner.index(pid) + 1:-1])
                    if not where and not entry['pdf'] and name.startswith(key):
                        entry['pdf'] = file_url(p)
                        continue
                    label = display_id(key) + ' · ' + (where or 'references')
                else:
                    label = '/'.join(inner[:-1]) or 'Topic folder'
                attach.setdefault(label, []).append({'name': name[:-4], 'url': file_url(p)})

            rows = []
            for pid, e in papers.items():
                key, ver = canon(pid)
                kinds = [(kind_of(n['base'], ''), n) for n in e['notes']]
                kinds.sort(key=lambda kn: (KIND_ORDER.index(kn[0]), kn[1]['base']))
                prim = next((n for k in PRIMARY_ORDER for kk, n in kinds if kk == k), kinds[0][1] if kinds else None)
                title = descriptors.get(key) or (prim['title'] if prim else '') or display_id(key)
                en = en_titles.get(key, '')
                if en.lower() == title.lower():
                    en = ''
                total, seen, links = {}, {}, []
                for k, _ in kinds:
                    total[k] = total.get(k, 0) + 1
                for k, n in kinds:
                    seen[k] = seen.get(k, 0) + 1
                    label = KIND_LABEL[k] or k
                    if total[k] > 1:
                        label += ' ' + str(seen[k])
                    links.append({'label': label, 'url': n['url'], 'full': n['raw']})
                if prim:
                    url, main_pdf, ext, full = prim['url'], False, False, prim['raw']
                elif e['pdf']:
                    url, main_pdf, ext, full = e['pdf'], True, False, 'PDF'
                else:
                    url, main_pdf, ext, full = 'https://arxiv.org/abs/' + display_id(key) + ver, False, True, 'arXiv'
                k_parts = [key, display_id(key), key + ver]
                for k, n in kinds:
                    k_parts += [k, KIND_LABEL[k], n['raw'], n['base']]
                rows.append({'id': key, 'disp': display_id(key), 'ver': ver, 'title': title, 'en': en,
                             'url': url, 'main_pdf': main_pdf, 'ext': ext, 'full': full,
                             'links': links, 'pdf': e['pdf'], 'k': ' '.join(x for x in k_parts if x)})
            rows.sort(key=lambda r: id_sort_key(r['id']), reverse=True)

            standalone.sort(key=lambda s: (s[0], KIND_ORDER.index(s[1]), s[2]['base']))
            groups = sorted(attach.items(), key=lambda kv: (kv[0] == 'Topic folder', kv[0]))
            topics.append({
                'dir': td,
                'name': pangu(td),
                'desc': desc,
                'overview': ({'url': overview['url'], 'title': overview['raw'],
                              'k': ' '.join([overview['raw'], desc, '总览 Overview'])} if overview else None),
                'n_notes': len(tn),
                'n_papers': len(rows),
                'n_standalone': len(standalone),
                'n_attach': sum(len(v) for v in attach.values()),
                'idw': round(max([len(r['disp']) for r in rows] or [10]) * 0.45 + 0.3, 2),
                'notes': grouped([(s, note_out(n, k)) for s, k, n in standalone]),
                'papers': rows,
                'attach': [{'label': g, 'k': g + ' ' + ' '.join(f['name'] for f in files), 'files': files}
                           for g, files in groups],
            })

    cross = [n for n in notes if n['parts'][0] in roots and len(n['parts']) == 2]
    used.update(n['rel'] for n in cross)
    other = sorted((n for n in notes if n['rel'] not in used),
                   key=lambda n: (n['parts'][0] if len(n['parts']) > 1 else '', n['base']))
    return {
        'counts': {'topics': len(topics), 'papers': len({r['id'] for t in topics for r in t['papers']}),
                   'notes': len(notes)},
        'cross': [note_out(n, kind_of(n['base'], '')) for n in cross],
        'topics': topics,
        'other': {'n_notes': len(other),
                  'notes': grouped([(n['parts'][0] if len(n['parts']) > 1 else '',
                                     note_out(n, kind_of(n['base'], ''))) for n in other])},
    }


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--notes', default='notes', help='已转换好的笔记目录（默认 notes）')
    ap.add_argument('--vault', default='', help='vault 克隆目录，用来读论文目录里的 LaTeXML HTML 补英文题名（可选）')
    ap.add_argument('--out', default='_data/notes_index.json', help='输出文件（默认 _data/notes_index.json）')
    args = ap.parse_args()

    if not os.path.isdir(args.notes):
        sys.exit('找不到笔记目录：' + args.notes)
    vault = args.vault if args.vault and os.path.isdir(args.vault) else ''
    data = build(args.notes, vault)

    text = json.dumps(data, ensure_ascii=False, indent=1) + '\n'
    os.makedirs(os.path.dirname(args.out) or '.', exist_ok=True)
    with open(args.out, 'w', encoding='utf-8', newline='\n') as f:
        f.write(text)
    c = data['counts']
    print('notes index: %d topics, %d papers, %d notes -> %s' % (c['topics'], c['papers'], c['notes'], args.out))
    missing = [r['disp'] for t in data['topics'] for r in t['papers'] if not r['en']]
    if missing:
        print('没有英文原题（可在 _data/notes_folders.yml 的 papers 里补）：' + ', '.join(missing))


if __name__ == '__main__':
    main()
