"""Replay one service against its real source, or verify the complete catalog offline."""
import argparse
import hashlib
import json
from pathlib import Path
import re
from urllib import parse, request

import yaml

ROOT = Path(__file__).resolve().parent


def catalog():
    return {row['slug']: row for row in json.loads((ROOT / 'examples.json').read_bytes())}


def read_config(row):
    raw = (ROOT / 'miners' / row['slug'] / 'miner.yaml').read_bytes()
    if hashlib.sha256(raw).hexdigest() != row['sha256']:
        raise ValueError('configuration digest mismatch')
    return yaml.safe_load(raw)


def make_url(cfg, supplied):
    """The caller provides typed upstream parameters, after intent extraction."""
    endpoint, = cfg['endpoints']
    schema = cfg['input_schema']['properties']
    if set(supplied) != set(schema):
        raise ValueError('missing or unexpected parameter')
    path = endpoint['external_path']
    query = []
    for group, spec in endpoint.get('params', {}).items():
        for prop in spec['required']:
            key = prop['name']
            value = supplied[key]
            rules = schema[key]
            if not isinstance(value, str) or not value.strip() or len(value) > rules.get('maxLength', 1024):
                raise ValueError('invalid parameter ' + key)
            if value not in rules.get('enum', [value]) or not re.fullmatch(rules.get('pattern', '.+'), value):
                raise ValueError('format or fixed value mismatch for ' + key)
            if group == 'path':
                if value in {'.', '..'} or any(char in value for char in '/\\?#'):
                    raise ValueError('expected one path segment')
                path = path.replace('{' + key + '}', parse.quote(value, safe=''))
            elif group == 'query':
                query.append((endpoint.get('param_map', {}).get(key, key), value))
            else:
                raise ValueError('unexpected parameter location')
    if '{' in path or not path.startswith('/') or not cfg['base_url'].startswith('https://'):
        raise ValueError('invalid target')
    return cfg['base_url'] + path + ('?' + parse.urlencode(query) if query else '')


def at(data, path):
    for key in path.split('.') if path else []:
        if key == '*':
            if len(data) != 1:
                raise ValueError('expected one market')
            data, = data.values()
        else:
            data = data[int(key) if isinstance(data, list) else key]
    return data


def records(row, payload, term):
    """Read the evidence fields. No generated text or guessed fallback values."""
    group = at(payload, row['root'])
    entries = group if isinstance(group, list) and row['slug'] != 'bitfinex-usd' else [group]
    key = row['key'].replace('{l}', term.lower()).replace('{X}', term.upper())
    values = []
    for entry in entries:
        try:
            value = at(entry, key)
        except (KeyError, IndexError, TypeError):
            continue
        if value is None or isinstance(value, (dict, list)) or not str(value).strip():
            continue
        values.append(str(value).strip())
    if row['slug'] == 'french-communes':
        values.sort(key=lambda name: name.casefold() != term.casefold())
    return values


def same_url(a, b):
    left, right = map(parse.urlsplit, (a, b))
    return (left.scheme, left.netloc, left.path, parse.parse_qsl(left.query)) == (
        right.scheme, right.netloc, right.path, parse.parse_qsl(right.query))


def verify(rows):
    lookup = json.loads((ROOT / 'discovery.json').read_bytes())
    targets = set()
    for slug, row in rows.items():
        cfg = read_config(row)
        ep, = cfg['endpoints']
        intent = row['intent']
        mapping = cfg['intent_mapping'][intent]
        assert cfg['kind'] == 'miner' and cfg['slug'] == slug
        assert ep['intents'] == cfg['semantics']['supported_intents'] == [intent]
        assert intent in lookup and ep['path'] == mapping['endpoint']
        assert set(mapping['input']) == set(cfg['input_schema']['properties'])
        assert set(mapping['output']) <= set(lookup[intent]['result']['fields'])
        assert ep['method'] == 'GET' and len(row['examples']) == 2
        target = (cfg['base_url'], ep['external_path'])
        assert target not in targets, target
        targets.add(target)
        for example in row['examples']:
            args = example['arguments']
            assert same_url(make_url(cfg, args), example['url']), slug
            assert example['sample'].strip() and example['bytes'] > 0
            for key, rule in mapping['input'].items():
                if rule['from'] == 'const':
                    assert args[key] == rule['value']
                else:
                    assert rule['from'] in lookup[intent]['result']['params']
        malformed = dict(row['examples'][0]['arguments'])
        if malformed:
            malformed[next(iter(malformed))] = ''
        else:
            malformed['extra'] = 'x'
        try:
            make_url(cfg, malformed)
        except ValueError:
            continue
        raise ValueError('accepted invalid arguments for ' + slug)
    print(f'{len(targets)} definitions, {2 * len(targets)} URL replays, {len(targets)} negative checks passed')


def live(row, sample, term):
    cfg = read_config(row)
    params = sample['arguments'].copy()
    term = term or sample['input']
    if term != sample['input']:
        if 'parameter' not in row:
            raise ValueError('fixed currency pair')
        key, template = row['parameter']
        params[key] = template.replace('{x}', term).replace('{l}', term.lower()).replace('{X}', term.upper())
    url = make_url(cfg, params)
    print(url)
    query = request.Request(url, headers={'Accept': 'application/json, application/geo+json',
                                        'User-Agent': 'FieldServices/1.0 (https://github.com/sqa2022)'})
    with request.urlopen(query, timeout=24) as response:
        data = json.loads(response.read(2_000_000))
    values = records(row, data, term)
    if not values:
        raise ValueError('no matching evidence field in response')
    print(json.dumps(values[:5], ensure_ascii=False))


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('slug', nargs='?')
    cli.add_argument('term', nargs='?', help='lookup term, identifier or ticker')
    cli.add_argument('--second', action='store_true', help='use the other recorded input')
    cmd = cli.parse_args()
    rows = catalog()
    if cmd.slug:
        item = rows[cmd.slug]
        live(item, item['examples'][int(cmd.second)], cmd.term)
    else:
        verify(rows)
