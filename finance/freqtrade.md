Freqtrade
=========

Эта страница посвящена платформе [Freqtrade](https://www.freqtrade.io/) - роботе, торгующем криптовалютой на биржах.


## Установка

См. [Docker quick start](https://www.freqtrade.io/en/stable/docker_quickstart/)


## Настройки

Настройки хранится в файле `config.json`.


### Описание некоторых нестроек

#### Пример 1

```json
{
    "dry_run": true,
    "dry_run_wallet": 1000,
    "max_open_trades": 10,
    "stake_amount": "unlimited",
    "stake_currency": "USDT",
    "tradable_balance_ratio": 0.99
}
```
`dry_run=true` означает, что бот запустится в режиме симуляции сделок, а `stake_amount: unlimited` означает, что бот делит весь депозит `dry_run_wallet=1000` долларов (`stake_currency=USDT`) между `max_open_trades=10` сделками, с учетом `tradable_balance_ratio=0.99`, то есть уделяет на каждую сделку чуть меньше `1000/10=100` долларов, чего должно быть достаточно для покрытия комиссий.


## Ссылки

- [Optimize Trading Strategies Using Freqtrade Crypto Trading Bot](https://www.youtube.com/watch?v=wq3uLSDJxUQ)
