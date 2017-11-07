## Ссылки

- https://blockchain.info - самый распространенный кошелек. Не дает скачать приватный ключ!
- https://blockchain.info/ - посмотреть информацию о транзакции (/tx/номер_транзакции)
- https://bitref.com/ - посмотреть информацию о кошельке (/номер_кошелька)
- [Running A Full Node](https://bitcoin.org/en/full-node)

## Docker и установка

- https://hub.docker.com/r/beli/bitcoin/~/dockerfile/
- https://hub.docker.com/r/bwstitt/bitcoin/~/dockerfile/
- https://hub.docker.com/r/amacneil/bitcoin/~/dockerfile/
- https://gist.github.com/nyanloutre/9015e60a00a5dfcc113d1d32386ae382 и обсуждение https://www.reddit.com/r/btc/comments/5oaxi2/dockerfile_for_bitcoin_unlimited/
- 

## Описание консольных команд (использовать как `bitcoin-cli COMMAND`)

Можно посмотреть весь список тут: https://en.bitcoin.it/wiki/Original_Bitcoin_client/API_calls_list

- `listreceivedbyaddress` - список адресов
- `getbalance` - баланс общий по всему кошельку
- `getnewaddress` - выдает новый адрес для получения биткойнов
- `listunspent` - посмотреть не потраченное
- `bitcoin-cli sendtoaddress <bitcoinaddress> $(bitcoin-cli getbalance) "" "" true` - отправить все деньги с кошелька на адрес `<bitcoinaddress>`.

### Защита (шифрование) кошелька wallet.dat

- `encryptwallet <passphrase>` - зашифровывает кошелек ключом `<passphrase>`
- `walletlock` - ключ шифрования убирается из памяти, и кошелек запирается. Чтобы сделать любую операцию, требующую незапертый кошелек, нужно будет сначала открыть его с помощью `walletpassphrase`
- `walletpassphrase <passphrase> <timeout>` - сохраняет ключ щифрования `<passphrase>` на `<timeout>` секунд в памяти
- `walletpassphrasechange <oldpassphrase> <newpassphrase>` - меняет ключ шифрования кошелька `<oldpassphrase>` на `<newpassphrase>`

Ссылки на отличное описание теории:

- [What's the difference between a wallet and an address?](https://bitcoin.stackexchange.com/questions/13059/whats-the-difference-between-a-wallet-and-an-address)
