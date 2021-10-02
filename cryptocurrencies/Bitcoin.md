## Ссылки

- https://blockchain.info - самый распространенный кошелек. Не дает скачать приватный ключ!
- https://blockchain.info/ - посмотреть информацию о транзакции (/tx/номер_транзакции)
- https://bitref.com/ - посмотреть информацию о кошельке (/номер_кошелька)
- [Running A Full Node](https://bitcoin.org/en/full-node)
- [RPC API](https://bitcoin.org/en/developer-reference#remote-procedure-calls-rpcs)
- [What's the difference between a wallet and an address?](https://bitcoin.stackexchange.com/questions/13059/whats-the-difference-between-a-wallet-and-an-address) - отличное описание теории


## Docker и установка

- https://hub.docker.com/r/beli/bitcoin/~/dockerfile/
- https://hub.docker.com/r/bwstitt/bitcoin/~/dockerfile/
- https://hub.docker.com/r/amacneil/bitcoin/~/dockerfile/
- https://gist.github.com/nyanloutre/9015e60a00a5dfcc113d1d32386ae382 и обсуждение https://www.reddit.com/r/btc/comments/5oaxi2/dockerfile_for_bitcoin_unlimited/ 


## Кошелек

Bitcoin Core не поддерживает BIP39, так что получить seed-фразу не получится.

`hdseedid` это то же самое что и `hdmasterkeyid` (последнее остается из-за обратной совместимости, было переименовано в `hdseedid` для большей ясности). Это `HASH160` от HD seed.

Новый кошелек можно получить, просто удалив старый файл `wallet.dat`. Будет создан новый. По необходимости, защитите его с помощью `encryptwallet <passphrase>`.


## Описание консольных команд (использовать как `bitcoin-cli COMMAND`)

Можно посмотреть весь список тут: https://en.bitcoin.it/wiki/Original_Bitcoin_client/API_calls_list

@ todo: добавить:
bitcoin-cli getblockchaininfo
bitcoin-cli getinfo
bitcoin-cli getnetworkinfo
bitcoin-cli getpeerinfo
bitcoin-cli getunspent
bitcoin-cli getwalletinfo
bitcoin-cli getworkinfo
bitcoin-cli stop
bitcoin-cli version

- `getbalance`: баланс общий по всему кошельку
- `listreceivedbyaddress`: список адресов и полученных на них сумм, с указанием транзакций
- `listaddressgroupings`: сгруппированные адреса c балансами на них
- `getnewaddress`: выдает новый адрес для получения биткойнов
- `sendtoaddress <bitcoinaddress> $(bitcoin-cli getbalance) "" "" true`: отправить все деньги с кошелька на адрес `<bitcoinaddress>`
- `listunspent`: показать список непотраченных выходов транзакций
- `createrawtransaction '[{"txid":"id","vout":n},...]' '[{"<bitcoinaddress>":amount},,...]'`: создает сырую неподписанную транзакцию в виде последовательности байтов, первый параметр - входы транзакций, второй - адреса куда и сколько перевести средств, все балансы указываются в биткойнах и его долях
- `signrawtransactionwithwallet <hex_rawtransaction>`: подписать с помощью кошелька сырую транзакцию (кошелек надо сначала разблокировать с помощью `walletpassphrase <passphrase> <timeout>`)
- `sendrawtransaction <hex_signedrawtransaction>`: валидирует и отсылает сырую подписанную транзакцию
- `getrawmempool` - выдает список транзакций в мемпуле
- `getrawtransaction txid 1` - Представляет JSON транзакции по ее `txid`, если последний параметр равен 1. Если не задан - то отдает ее сериализованное представление


### Команды защиты (шифрования) кошелька wallet.dat

- `encryptwallet <passphrase>` - зашифровывает кошелек ключом `<passphrase>`
- `walletlock` - ключ шифрования убирается из памяти, и кошелек запирается. Чтобы сделать любую операцию, требующую незапертый кошелек, нужно будет сначала открыть его с помощью `walletpassphrase`
- `walletpassphrase <passphrase> <timeout>` - разблокировать кошелек с помощью пароля `<passphrase>` на `<timeout>` секунд, иными словами, сохраняет ключ шифрования `<passphrase>` на `<timeout>` секунд в памяти
- `walletpassphrasechange <oldpassphrase> <newpassphrase>` - меняет ключ шифрования кошелька `<oldpassphrase>` на `<newpassphrase>`
- `dumpwallet /some/filepath/wallet.txt` - записывает незашифрованный кошелек в простом текстовом файле


## Как создать свою транзакцию

1. Сначала выбрать выходы транзакций для траты из всех что есть:

        bitcoin-cli listunspent

2. Посчитать и четко прописать, сколько монет, с каких выходов и на какие адреса отсылать. Не забыть сдачу на свой адрес, если она образуется! Сумма входов минус сумма выходов = комиссия майнеру, ее надо заложить на уровне 1-10 сатоши за байт (это величина динамическая, и периодически надо смотреть, какие комиссии сейчас в среднем по сети, хорошая визуализация есть например на [mempool.space](https://mempool.space/)). Средняя длина типовой транзакции, которая тратит 1 выход, на два кошелька (один кошелек- собственно перевод, второй - сдача) = 247 байт, таким образом нужно заложить комиссию около 247 * 1 = 247 сатоши, или, для ровного счета и округляя в большую сторону (больше шансов что транзакция быстро пройдет), `0,0000025` биткойна. Или, более сбалансированно, `0,000003` (три миллионных) битка. (Для справки, средняя длина транзакции вида "тратим 1 выход на 1 вход", например, когда переводим все с одного адреса (выхода) на другой без остатка, равняется 217 байт)

3. Затем, создать "сырую" транзакцию, указав выходы и адреса, на которые надо отсылать транзакции, вручную:

        bitcoin-cli createrawtransaction '[{"txid":"id","vout":n},...]' '[{"<bitcoinaddress>":amount},,...]'

    На выходе получится последовательность байт, что и есть "сырая транзакция"

4. Разблокировать кошелек, чтобы сырую транзакцию можно было подписать:

        bitcoin-cli walletpassphrase '<PASSWORD>' <TIMEOUT>

5. Подписать сырую транзакцию:

        bitcoin-cli signrawtransactionwithwallet <RAW_TRANSACTION>

    На выходе получится подписанная транзакция в виде последовательности байт, чуть длинее неподписанной.

6. Провалидировать и затем отослать транзакцию в сеть:

        bitcoin-cli sendrawtransaction <RAW_SIGNED_TRANSACTION>
