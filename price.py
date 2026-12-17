"""Compare explicit per-million price quotes from local JSON files or HTTPS URLs."""
import argparse
from decimal import Decimal
import json
from pathlib import Path
import urllib.parse
import urllib.request

FIELDS = ('input', 'cacheRead', 'output')


def read(source):
    if source.startswith('https://'):
        parts = urllib.parse.urlsplit(source)
        if not parts.hostname or parts.username is not None or parts.query or parts.fragment:
            raise ValueError('Use a public URL without credentials or query parameters')
        with urllib.request.urlopen(source, timeout=12) as response:
            raw = response.read(5_000_001)
    else:
        raw = Path(source).read_bytes()
    if len(raw) > 5_000_000:
        raise ValueError('Price file exceeds 5 MB')
    return json.loads(raw, parse_float=Decimal)['models']


def compare(models, name, counts):
    if len(counts) != 3 or any(type(n) is not int or n < 0 for n in counts):
        raise ValueError('Supply three nonnegative integer token counts')
    for model in models:
        if model['id'] != name:
            continue
        for row in model['offers']:
            if row.get('unit') != 'PER_MILLION_TOKENS':
                continue
            cost = Decimal(0)
            for key, count in zip(FIELDS, counts):
                if count:
                    rate = row.get(key)
                    if rate is None:
                        break
                    rate = Decimal(str(rate))
                    if not rate.is_finite() or rate < 0:
                        raise ValueError('Invalid quote')
                    cost += rate * count / 1_000_000
            else:
                yield row['currency'], cost, row['group']


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('sources', nargs='+')
    p.add_argument('--model', required=True)
    p.add_argument('--tokens', type=int, nargs=3, required=True, metavar=('UNCACHED', 'CACHE_READ', 'OUTPUT'))
    args = p.parse_args()
    try:
        quotes = sorted((currency, cost, source, group) for source in args.sources
                        for currency, cost, group in compare(read(source), args.model, args.tokens))
    except (OSError, ValueError, KeyError, TypeError, ArithmeticError) as e:
        p.error('Invalid or unavailable price data: ' + type(e).__name__)
    if not quotes:
        p.error('No complete matching per-million quotes')
    print(json.dumps([dict(currency=c, cost=format(v, 'f'), source=s, group=g)
                      for c, v, s, g in quotes], ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
