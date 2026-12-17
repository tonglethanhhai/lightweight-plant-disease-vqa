"""
scripts/analyze_errors.py

Paraphrase error analyses reported in the revised TAIMMA 2027 paper (Sect. 3 and 5.4, Table 7),
computed only from the released per-pair predictions -- no model is run.

  1. Error decomposition on the paraphrase test set, per configuration (mean +- sample std over seeds).
     Each paraphrase pair is exactly one of
        correct
        wrong_group    answer from the other intent's output space (13 class names vs Yes./No.)
        image_error    answer in the correct group but wrong, and the SAME pair is also wrong
                       under the template question
        wording_error  answer in the correct group but wrong only under the paraphrase
  2. Cell analysis: accuracy per (disease of the image, intent, test phrasing), pooled over seeds,
     and per (disease, intent) group the gap between the worst phrasing and the template question.
  3. Optional (--data_dir): split disjointness of the RiMa VQA splits -- shared image ids / paths and
     byte-identical image files (MD5) between train, val and test.

Inputs : results/<stage>/<configuration>/seed<N>/predictions_test.csv.gz
         results/<stage>/<configuration>/seed<N>/predictions_test_paraphrase.csv.gz
Outputs: results/tables/error_decomposition.{md,json}, results/tables/cell_analysis.csv
         (+ results/tables/split_disjointness.json with --data_dir)

Usage (from the repository root):
    python scripts/analyze_errors.py
    python scripts/analyze_errors.py --data_dir /path/to/rima_vqa_dataset [--image_root /path/to/images_root]
"""
import argparse
import collections
import csv
import gzip
import hashlib
import json
import statistics
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / 'results'
TABLES = RESULTS / 'tables'
YN = {'Yes.', 'No.'}
KINDS = ('correct', 'wrong_group', 'image_error', 'wording_error')
CELL_MODELS = ('combined/mnet_lstm_finetuned_concat_raw',
               'combined/mnet_lstm_finetuned_concat_raw_paraphrases',
               'combined/mnet_bert_finetuned_mutan_paraphrases',
               'combined/vit_bert_finetuned_mutan_paraphrases')


def configurations():
    return sorted(str(p.parent.parent.relative_to(RESULTS)).replace('\\', '/')
                  for p in RESULTS.glob('*/*/seed42/predictions_test_paraphrase.csv.gz'))


def seeds_of(model):
    return sorted(int(d.name[4:]) for d in (RESULTS / model).glob('seed*')
                  if (d / 'predictions_test_paraphrase.csv.gz').exists())


def preds(model, seed, para):
    name = 'predictions_test_paraphrase.csv.gz' if para else 'predictions_test.csv.gz'
    with gzip.open(RESULTS / model / f'seed{seed}' / name, 'rt', encoding='utf-8', newline='') as f:
        return {r['id']: r for r in csv.DictReader(f)}


def correct(r):
    return r['pred_answer'] == r['gt_answer']


def decompose(model):
    per_seed = collections.defaultdict(list)
    for s in seeds_of(model):
        T, P = preds(model, s, False), preds(model, s, True)
        c = collections.Counter()
        for i, p in P.items():
            if correct(p):
                c['correct'] += 1
            elif (p['pred_answer'] in YN) != (p['category'] == 'presence'):
                c['wrong_group'] += 1
            elif not correct(T[i]):
                c['image_error'] += 1
            else:
                c['wording_error'] += 1
        for k in KINDS:
            per_seed[k].append(100.0 * c[k] / len(P))
    return {k: {'mean': statistics.fmean(v), 'std': statistics.stdev(v) if len(v) > 1 else 0.0,
                'per_seed': v} for k, v in per_seed.items()}


def cells(model):
    # disease of each image = ground truth of its perception question
    disease_of = {r['image_id']: r['gt_answer'] for r in preds(model, seeds_of(model)[0], False).values()
                  if r['category'] == 'perception'}
    acc = collections.defaultdict(lambda: [0, 0])
    for s in seeds_of(model):
        for para in (False, True):
            for p in preds(model, s, para).values():
                q = p['question'] if para else 'TEMPLATE'
                k = (disease_of[p['image_id']], p['category'], q)
                acc[k][0] += int(correct(p))
                acc[k][1] += 1
    rows, groups = [], collections.defaultdict(dict)
    for (d, cat, q), (a, n) in acc.items():
        rows.append({'model': model, 'disease': d, 'intent': cat, 'question': q,
                     'n_pairs_all_seeds': n, 'accuracy': round(100.0 * a / n, 2)})
        groups[(d, cat)][q] = 100.0 * a / n
    gaps = {g: min(v for q, v in qs.items() if q != 'TEMPLATE') - qs['TEMPLATE'] for g, qs in groups.items()}
    para_cells = [r for r in rows if r['question'] != 'TEMPLATE']
    summary = {'groups': len(groups), 'paraphrase_cells': len(para_cells),
               'worst_cell': min(para_cells, key=lambda r: r['accuracy']),
               'worst_gap': min(gaps.values()),
               'groups_gap_below_-5': sorted(f'{d} | {c}' for (d, c), g in gaps.items() if g < -5)}
    return rows, summary


def disjointness(data_dir, image_root):
    D = Path(data_dir)
    root = Path(image_root) if image_root else D
    splits = {s: json.load(open(D / f'{s}.json', encoding='utf-8')) for s in ('train', 'val', 'test')}
    pairs = (('train', 'val'), ('train', 'test'), ('val', 'test'))
    ids = {s: {x['image_id'] for x in v} for s, v in splits.items()}
    paths = {s: {x['image_path'] for x in v} for s, v in splits.items()}
    h = {s: {hashlib.md5((root / p).read_bytes()).hexdigest() for p in paths[s]} for s in splits}
    return {'images': {s: len(paths[s]) for s in splits},
            'shared_image_ids': {f'{a}-{b}': len(ids[a] & ids[b]) for a, b in pairs},
            'shared_image_paths': {f'{a}-{b}': len(paths[a] & paths[b]) for a, b in pairs},
            'shared_md5': {f'{a}-{b}': len(h[a] & h[b]) for a, b in pairs},
            'within_split_duplicate_files': {s: len(paths[s]) - len(h[s]) for s in splits}}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--data_dir', default=None, help='RiMa VQA folder with train/val/test.json')
    ap.add_argument('--image_root', default=None, help='image root (default: --data_dir)')
    args = ap.parse_args()
    TABLES.mkdir(parents=True, exist_ok=True)

    if args.data_dir:
        dj = disjointness(args.data_dir, args.image_root)
        (TABLES / 'split_disjointness.json').write_text(json.dumps(dj, indent=2), encoding='utf-8')
        print('split disjointness:', json.dumps(dj))

    dec = {m: decompose(m) for m in configurations()}
    all_rows, cell_summary = [], {}
    for m in CELL_MODELS:
        rows, summ = cells(m)
        all_rows += rows
        cell_summary[m] = summ
    with open(TABLES / 'cell_analysis.csv', 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=list(all_rows[0]))
        w.writeheader()
        w.writerows(sorted(all_rows, key=lambda r: (r['model'], r['intent'], r['disease'], r['question'])))

    (TABLES / 'error_decomposition.json').write_text(
        json.dumps({'decomposition': dec, 'cells': cell_summary}, indent=2), encoding='utf-8')
    lines = ['# Paraphrase-test error decomposition (% of paraphrase pairs, mean ± std over seeds)', '',
             'image_error = correct group, wrong, and also wrong under the template; '
             'wording_error = correct group, wrong only under the paraphrase.', '',
             '| Configuration | Correct | Wrong-group | Image error | Wording error |', '|---|---:|---:|---:|---:|']
    for m, d in dec.items():
        lines.append(f'| {m} | ' + ' | '.join(f"{d[k]['mean']:.2f} ± {d[k]['std']:.2f}" for k in KINDS) + ' |')
    lines += ['', '# Cell analysis (disease × intent × test phrasing, pooled over seeds)', '']
    for m, s in cell_summary.items():
        wc = s['worst_cell']
        lines.append(f"- {m}: {s['paraphrase_cells']} paraphrase cells in {s['groups']} groups; worst cell "
                     f"{wc['accuracy']:.1f}% ({wc['disease']} | {wc['intent']} | {wc['question']}); worst "
                     f"phrasing-vs-template gap {s['worst_gap']:.1f} pts; groups with gap < -5: "
                     f"{len(s['groups_gap_below_-5'])}")
    (TABLES / 'error_decomposition.md').write_text('\n'.join(lines) + '\n', encoding='utf-8')
    print('\n'.join(lines))


if __name__ == '__main__':
    main()
