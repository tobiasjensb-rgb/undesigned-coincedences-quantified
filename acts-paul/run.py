"""Test 1: which (person, place) pairs do groups of letters share with a story, against chance?
Also writes the claims for test 2. Usage: run.py [claims <file>]"""
import json, random, sys, pathlib
HERE = pathlib.Path(__file__).parent
GROUPS = {'undisputed': ['Romans', '1 Corinthians', '2 Corinthians', 'Galatians', 'Philippians', '1 Thessalonians'],
          'disputed': ['Ephesians', 'Colossians', '2 Thessalonians'],
          'pastoral': ['1 Timothy', '2 Timothy', 'Titus'],
          'made up': ['Laodiceans', 'Paul and Seneca', 'Third letter to the Corinthians, with its story']}
STORIES = {'Acts': 'Acts', 'Paul and Thecla': 'Paul and Thecla'}
PERSON = {'Saul': 'Paul', 'Silvanus': 'Silas', 'Prisca': 'Priscilla', 'Cephas': 'Peter', 'Eutyches': 'Eutychus',
          'John who was called Mark': 'Mark', 'Trophimus the Ephesian': 'Trophimus', 'Gaius of Derbe': 'Gaius',
          'Philip the evangelist': 'Philip', 'Sopater of Beroea': 'Sopater'}
PLACE = {'Thessalonians': 'Thessalonica', 'GALILEE': 'Galilee', 'Greece': 'Achaia', 'Antioch of Pisidia': 'Antioch (Pisidia)'}
PROVINCE = {c: p for p, cs in {
    'Macedonia': 'Philippi Thessalonica Beroea Amphipolis Apollonia', 'Achaia': 'Corinth Cenchreae Athens',
    'Asia': 'Ephesus Miletus Troas Colossae Laodicea Assos', 'Italy': 'Rome Puteoli Rhegium Reate',
    'Judea': 'Jerusalem Caesarea Joppa Lydda', 'Syria': 'Antioch Damascus Seleucia', 'Lycaonia': 'Iconium Lystra Derbe',
    'Lycia': 'Myra Patara', 'Cyprus': 'Paphos Salamis', 'Cilicia': 'Tarsus', 'Crete': 'Nicopolis_'}.items() for c in cs.split()}
# Left out by the reader of Acts although the text names him in Corinth (18:17); found by the completeness check below.
ADDED = {'Acts': [{'person': 'Sosthenes', 'place': 'Corinth', 'how': 'at', 'ref': '18:17'}]}


def load():
    texts = {}
    for f in sorted((HERE / 'data').glob('w*.json')):
        texts.update(json.loads(f.read_text()))
    for name, extra in ADDED.items():
        texts[name] += extra
    out = {}
    for name, rows in texts.items():
        out[name] = [dict(r, person=PERSON.get(r['person'], r['person']), place=PLACE.get(r['place'], r['place'])) for r in rows]
    for r in out['2 Timothy']:                       # 3:11 names Antioch, Iconium, Lystra together: the Pisidian one
        if r['place'] == 'Antioch':
            r['place'] = 'Antioch (Pisidia)'
    for r in out['Paul and Thecla']:
        if r['place'] == 'Antioch':
            r['place'] = 'Antioch (Pisidia)'
    return out


def same(a, b):
    return a == b or PROVINCE.get(a) == b or PROVINCE.get(b) == a


def matches(pairs, story):
    return sum(any(p == q and same(x, y) for q, y in story) for p, x in pairs)


def test(pairs, story, deals=10000):
    people, places = {p for p, _ in story}, {x for _, x in story}
    known = sorted({(p, x) for p, x in pairs if p in people and any(same(x, y) for y in places)})
    if len(known) < 2:
        return {'claims': len(known), 'shared': matches(known, story)}
    got, rng, tot, reach = matches(known, story), random.Random(1), 0, 0
    names, locs = [p for p, _ in known], [x for _, x in known]
    for _ in range(deals):
        rng.shuffle(names)
        m = matches(list(zip(names, locs)), story)
        tot += m
        reach += m >= got
    return {'claims': len(known), 'shared': got, 'chance': round(tot / deals, 1), 'deals reaching it': round(reach / deals, 4),
            'not shared': [f'{p} - {x}' for p, x in known if not matches([(p, x)], story)]}


def main():
    t = load()
    if sys.argv[1:2] == ['claims']:
        return claims(t, pathlib.Path(sys.argv[2]))
    out = {}
    for sname, s in STORIES.items():
        story = {(r['person'], r['place']) for r in t[s]}
        for g, names in GROUPS.items():
            pairs = {(r['person'], r['place']) for n in names for r in t[n]}
            res = {'without Paul': test({c for c in pairs if c[0] != 'Paul'}, story),
                   'Paul': {'claims': len({c for c in pairs if c[0] == 'Paul'}), 'shared': matches({c for c in pairs if c[0] == 'Paul'}, story)}}
            ppl = {p for p, _ in pairs} - {'Paul'}
            res['people'] = {'named with a place': len(ppl), 'also in the story': len(ppl & {p for p, _ in story})}
            out[f'{g} / {sname}'] = res
    (HERE / 'results.json').write_text(json.dumps(out, indent=1))
    print(json.dumps(out, indent=1))


def claims(t, dest):
    """Real claims mixed with copies whose place is swapped with that of another claim in the same group."""
    how = {'at': 'was in', 'to': 'came to', 'from': 'left', 'planned': 'was to go to', 'lives': 'lived in'}
    story = {(r['person'], r['place']) for r in t['Acts']}
    people, places = {p for p, _ in story}, {x for _, x in story}
    rng, rows = random.Random(7), []
    for g, names in GROUPS.items():
        real = {(r['person'], r['place']): r['how'] for n in names for r in t[n]
                if r['person'] in people and any(same(r['place'], y) for y in places)}
        for (p, x), h in sorted(real.items()):
            rows.append({'group': g, 'kind': 'real', 'text': f'{p} {how[h]} {x}.'})
            other = sorted({y for _, y in real if not any(q == p and same(y, z) for q, z in real)})
            if other:
                rows.append({'group': g, 'kind': 'altered', 'text': f'{p} {how[h]} {rng.choice(other)}.', 'of': f'{p} {how[h]} {x}.'})
    rng.shuffle(rows)
    for i, r in enumerate(rows):
        r['id'] = f'K{i + 1}'
    (HERE / 'data' / 'claims_key.json').write_text(json.dumps(rows, indent=1))
    dest.write_text(json.dumps([{'id': r['id'], 'claim': r['text']} for r in rows], indent=0))
    print(len(rows), 'claims')


if __name__ == '__main__':
    main()
