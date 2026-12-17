# ai-api-price

[中文](README.md)

Run `python3 price.py example.json --model demo --tokens 100000 20000 20000` with Python 3.9+. Expected result is 0.03618 credits. Test with `python3 -m unittest`.

Pass multiple trusted files or public HTTPS price sheets using the example schema. Counts are uncached input, cache reads and output. Only explicit per-million prices including group multipliers are supported. Incomplete quotes are skipped. Compare settlement rates and plan conditions separately. Long-context pricing and cache writes are excluded.
