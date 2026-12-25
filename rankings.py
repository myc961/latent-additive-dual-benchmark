"""用已公开的逐组分数重建三个口径的统计表。只使用 Python 标准库。"""
import csv
import io
import sys
from pathlib import Path
from statistics import fmean

ROOT = Path(__file__).resolve().parent
SCOPES = [('GSE90063', 9), ('GSE90063', 12), ('GSE211862', 12)]
SEEDS = {42, 314, 2718, 51735, 44345, 37769}


def read_pairs():
    data = {}
    with (ROOT / 'data/paired.csv').open(encoding='utf-8', newline='') as src:
        for row in csv.DictReader(src):
            key = (row['dataset'], row['fold'], int(row['seed']), row['method'])
            if key in data or key[2] not in SEEDS:
                raise ValueError(key)
            data[key] = row
    return data


def rankings(data):
    methods = sorted({k[3] for k in data})
    for db, n in SCOPES:
        folds = sorted({f for d, f, s, m in data if d == db and
                        (n == 12 or not f.startswith('panel1__'))})
        if len(folds) != n:
            raise ValueError((db, n, folds))
        stats = []
        for method in methods:
            pairs = [(data[db, f, s, method], data[db, f, s, 'Base'])
                     for f in folds for s in sorted(SEEDS)]
            clean = [(x, y) for x, y in pairs
                     if int(x['nonpositive_log']) == int(y['nonpositive_log']) == 0]
            def diff(x, y):
                return float(x['cos']) - float(y['cos'])
            up = sum(fmean(diff(x, y) for x, y in pairs if x['fold'] == f) > 0
                     for f in folds)
            record = dict(dataset=db, directions=n, method=method, pairs=len(pairs))
            for metric in ('cos', 'mmd', 'rmse'):
                record[metric] = fmean(float(x[metric]) for x, y in pairs)
            record.update(delta=fmean(diff(x, y) for x, y in pairs), up=up,
                          invalid=len(pairs)-len(clean),
                          strict_cos=fmean(float(x['cos']) for x, y in clean) if clean else '',
                          strict_delta=fmean(diff(x, y) for x, y in clean) if clean else '')
            for k in ('same_r', 'win', 'var_ratio'):
                values = [float(x[k]) for x, y in pairs if x[k] != '']
                record[k] = (int(sum(values)) if k == 'win' else fmean(values)) if len(values) == len(pairs) else ''
            stats.append(record)
        yield from sorted(stats, key=lambda r: -r['cos'])


def render():
    results = list(rankings(read_pairs()))
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=list(results[0]), lineterminator='\n')
    w.writeheader()
    for row in results:
        w.writerow({k: format(v, '.12g') if isinstance(v, float) else v for k, v in row.items()})
    return buf.getvalue()


if __name__ == '__main__':
    result = render()
    if '--check' in sys.argv:
        saved = (ROOT / 'data/ranking.csv').read_text(encoding='utf-8')
        if saved != result:
            raise SystemExit('Mismatch in data/ranking.csv')
        print('OK:', len(result.splitlines()) - 1, 'ranking rows')
    else:
        sys.stdout.write(result)
