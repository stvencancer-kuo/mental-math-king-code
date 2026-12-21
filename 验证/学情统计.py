# -*- coding: utf-8 -*-
"""
学情统计（离线，先统计再后台）
================================
按题型统计全班的「正确率 = 答对 / 作答」，帮助老师发现薄弱题型。

数据来源（二选一）：
  1. 游戏导出的「存档备份」JSON —— 推荐，含 typeStat（按题型的答对/作答原始数据）
  2. 游戏导出的 Excel（成绩总表）—— 没有按题型作答总数，只能统计"错题按题型分布"，作为补充

用法：
  python 学情统计.py <存档备份.json> [--md 输出.md] [--csv 输出.csv]
  python 学情统计.py <成绩.xlsx>     [--md 输出.md] [--csv 输出.csv]

不带输出参数时，只把报表打印到屏幕。
题型名称映射：addsub=小数加减法 / mul=小数乘法 / unit=单位换算 / letter=用字母表示 / factor=倍数与因数。
（注：typeStat 的键是游戏里显示的中文题型名，如「小数加减法」，脚本两种都认。）
"""
import sys, os, json, argparse, collections

TYPE_ALIAS = {
    '小数加减法':'小数加减法','addsub':'小数加减法',
    '小数乘法':'小数乘法','mul':'小数乘法',
    '单位换算':'单位换算','unit':'单位换算',
    '用字母表示':'用字母表示','letter':'用字母表示',
    '倍数与因数':'倍数与因数','factor':'倍数与因数',
    '多边形面积':'多边形面积','poly':'多边形面积',
    '未分类':'未分类',
}
TYPE_ORDER = ['小数加减法','小数乘法','单位换算','用字母表示','倍数与因数','多边形面积','未分类']


def norm_type(k):
    return TYPE_ALIAS.get(str(k).strip(), str(k).strip())


def load_json(path):
    d = json.load(open(path, encoding='utf-8'))
    if not isinstance(d, dict) or d.get('app') != 'wzks':
        raise ValueError('这不是「王者口算」导出的存档备份 JSON')
    return d.get('stu', {})


def load_xlsx(path):
    """从 Excel 的错题分表里统计错题按题型分布（无作答总数，正确率不可用）。"""
    try:
        import openpyxl
    except ImportError:
        raise RuntimeError('读 Excel 需要 openpyxl：pip install openpyxl')
    wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
    wrong_by_type = collections.Counter()
    total_wrong = 0
    for ws in wb.worksheets:
        rows = list(ws.iter_rows(values_only=True))
        hdr = None
        for i, row in enumerate(rows[:10]):
            cells = [str(c).strip() if c is not None else '' for c in row]
            if '题型' in cells and '题目' in cells:
                hdr = (i, cells)
                break
        if not hdr:
            continue
        hi, cells = hdr
        ti = cells.index('题型')
        qi = cells.index('题目')
        for row in rows[hi+1:]:
            if qi >= len(row) or row[qi] in (None, ''):
                continue
            t = str(row[ti]).strip() if ti < len(row) and row[ti] is not None else ''
            if not t:
                continue
            wrong_by_type[norm_type(t)] += 1
            total_wrong += 1
    return {'_xlsx_wrong': wrong_by_type, '_xlsx_total': total_wrong}


def report_from_stu(stu):
    agg = collections.defaultdict(lambda: {'c':0,'t':0,'n':0})
    for sid, r in stu.items():
        ts = (r or {}).get('typeStat') or {}
        if not isinstance(ts, dict):
            continue
        for k, v in ts.items():
            if not isinstance(v, dict):
                continue
            t = norm_type(k)
            c = int(v.get('c') or 0); tot = int(v.get('t') or 0)
            if tot <= 0:
                continue
            agg[t]['c'] += c
            agg[t]['t'] += tot
            agg[t]['n'] += 1
    rows = []
    for t in TYPE_ORDER:
        if t not in agg:
            continue
        a = agg[t]
        rows.append([t, a['t'], a['c'],
                     ('%.1f%%' % (a['c']*100.0/a['t'])) if a['t'] else '-', a['n']])
    for t in sorted(agg.keys()):
        if t in TYPE_ORDER:
            continue
        a = agg[t]
        rows.append([t, a['t'], a['c'],
                     ('%.1f%%' % (a['c']*100.0/a['t'])) if a['t'] else '-', a['n']])
    return rows, ''


def report_from_xlsx(data):
    wt = data['_xlsx_wrong']; total = data['_xlsx_total']
    rows = []
    for t in TYPE_ORDER + sorted(k for k in wt if k not in TYPE_ORDER):
        if wt.get(t):
            rows.append([t, '（无作答总数）', '-', '错题 %d 条' % wt[t], '-'])
    return rows, '（Excel 只有错题明细、没有按题型作答总数，无法算正确率；下面列的是错题分布）'


def markdown(rows, note, title='王者口算 · 题型学情统计'):
    out = ['# ' + title, '']
    if note:
        out += ['> ' + note, '']
    out += ['| 题型 | 作答数 | 答对数 | 正确率 | 涉及人数 |',
            '| --- | ---: | ---: | ---: | ---: |']
    for r in rows:
        out.append('| %s | %s | %s | %s | %s |' % tuple(r))
    if not rows:
        out.append('| （暂无数据） | - | - | - | - |')
    out += ['', '生成时间：本地离线统计。']
    return '\n'.join(out)


def csv_text(rows):
    out = ['题型,作答数,答对数,正确率,涉及人数']
    for r in rows:
        out.append(','.join('"%s"' % str(x).replace('"','""') for x in r))
    return '\n'.join(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('input', help='存档备份 JSON 或成绩 Excel 路径')
    ap.add_argument('--md', help='输出 Markdown 报告路径')
    ap.add_argument('--csv', help='输出 CSV 路径')
    args = ap.parse_args()

    path = args.input
    if not os.path.exists(path):
        raise SystemExit('文件不存在：' + path)
    if path.lower().endswith('.json'):
        rows, note = report_from_stu(load_json(path))
    elif path.lower().endswith(('.xlsx','.xlsm')):
        rows, note = report_from_xlsx(load_xlsx(path))
    else:
        raise SystemExit('不支持的文件类型（请给 .json 或 .xlsx）：' + path)

    print(markdown(rows, note))
    if args.md:
        open(args.md, 'w', encoding='utf-8').write(markdown(rows, note))
        print('\n已写 Markdown：' + args.md)
    if args.csv:
        open(args.csv, 'w', encoding='utf-8-sig').write(csv_text(rows))
        print('已写 CSV：' + args.csv)


if __name__ == '__main__':
    main()
