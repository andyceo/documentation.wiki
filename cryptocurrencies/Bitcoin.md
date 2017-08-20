## Ссылки

- https://blockchain.info - самый распространенный кошелек. Не дает скачать приватный ключ!
- https://blockchain.info/ - посмотреть информацию о транзакции (/tx/номер_транзакции)
- https://bitref.com/ - посмотреть информацию о кошельке (/номер_кошелька)

## Docker и установка

- https://hub.docker.com/r/beli/bitcoin/~/dockerfile/
- https://hub.docker.com/r/bwstitt/bitcoin/~/dockerfile/
- https://hub.docker.com/r/amacneil/bitcoin/~/dockerfile/
- https://gist.github.com/nyanloutre/9015e60a00a5dfcc113d1d32386ae382 и обсуждение https://www.reddit.com/r/btc/comments/5oaxi2/dockerfile_for_bitcoin_unlimited/
- 

## Описание консольных команд (использовать как `bitcoin-cli COMMAND`)

- `listreceivedbyaddress` - список адресов
- `getbalance` - баланс общий по всему кошельку
- `getnewaddress` - выдает новый адрес для получения биткойнов
- `listunspent` - посмотреть не потраченное
- `bitcoin-cli sendtoaddress <bitcoinaddress> $(bitcoin-cli getbalance) "" "" true` - отправить все деньги с кошелька на адрес `<bitcoinaddress>`.

Ссылки на отличное описание теории:

- [What's the difference between a wallet and an address?](https://bitcoin.stackexchange.com/questions/13059/whats-the-difference-between-a-wallet-and-an-address)
