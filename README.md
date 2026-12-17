# ai-api-price

[English](README.en.md)

用 Python 3.9+ 标准库离线复算账单，也能并列比较多个同格式的公开价卡。不需要 API Key。

```sh
python3 price.py example.json --model demo --tokens 100000 20000 20000
python3 price.py https://sub.nyoru.com/pricing.json --model gpt-6.2-sol --tokens 100000 20000 20000
python3 -m unittest
```

参数依次是未缓存输入、缓存读取、输出。示例结果是 0.03618 站内额度。如果总输入已含缓存，先减去缓存读取。多个文件名或 URL 用空格隔开。可按 example.json 将其他站点的已含倍率单价整理到同一格式。仅接受每百万 Token 明码报价，缺失所需价格的行会跳过，按记账单位再按金额排序。

同名额度的充值汇率可能不同，请自行核对分组权限、长上下文、缓存写入和套餐规则。仅使用可信公开价卡，结果不表示实际付款或质量排名。

[在线计算](https://sub.nyoru.com/guide/api-cost?utm_source=github) · ycore-api 维护 · MIT
