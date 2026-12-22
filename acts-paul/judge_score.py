"""Test 2: real claims against copies with a swapped place, as judged by a reader who had only Acts."""
import collections, json, pathlib, random
HERE = pathlib.Path(__file__).parent
key = json.loads((HERE / 'data/claims_key.json').read_text())
said = {j['id']: j for j in json.loads((HERE / 'data/judge.json').read_text())}
out = {}
for who in ('all', 'without Paul'):
    rows = [r for r in key if who == 'all' or not r['text'].startswith('Paul ')]
    for g in ('undisputed', 'disputed', 'pastoral', 'made up'):
        c = {k: collections.Counter(said[r['id']]['verdict'] for r in rows if r['group'] == g and r['kind'] == k) for k in ('real', 'altered')}
        real = {r['text']: said[r['id']]['verdict'] for r in rows if r['group'] == g and r['kind'] == 'real'}
        pairs = [(real[r['of']], said[r['id']]['verdict']) for r in rows if r['group'] == g and r['kind'] == 'altered']
        def beat(good, first=0):
            d = [(a in good, b in good) for a, b in pairs]
            w, l = sum(a and not b for a, b in d), sum(b and not a for a, b in d)
            return f'{w} of {w + l}'
        out[f'{g}, {who}'] = {'real': dict(c['real']), 'altered': dict(c['altered']),
                              'real is same or fits, altered not': beat({'same', 'fits'}), 'altered conflicts, real not': beat({'same', 'fits', 'silent'})}
(HERE / 'results_judge.json').write_text(json.dumps(out, indent=1))
for k, v in out.items(): print(k, v)
print([(r['text'], said[r['id']]['why']) for r in key if r['kind'] == 'real' and said[r['id']]['verdict'] == 'conflict'])
