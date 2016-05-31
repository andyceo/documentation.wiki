## PrimeCoin

  * wget http://sourceforge.net/projects/primecoin/files/0.1.2/primecoin-0.1.2-linux.tar.gz/download -O primecoin.tar.gz
  * tar -xzvf primecoin.tar.gz
  * Rename extracted folder to primecoin
  * sudo mv primecoin/bin/64/primecoind /usr/local/bin/primecoind
  * touch /home/andyceo/.primecoin/primecoin.conf
  * run `primecoind --daemon`
  * follow the instructions: set username and apssword to /home/andyceo/.primecoin/primecoin.conf


## NameCoin

  * wget -O /tmp/namecoin.tgz http://dot-bit.org/files/namecoin_linux`getconf LONG_BIT`.tgz
  * tar xfz /tmp/namecoin.tgz
  * sudo mv namecoind /usr/local/bin/namecoind
  * NMCPASS=`openssl rand -base64 15` printf "rpcuser="$USER"\nrpcpassword="$NMCPASS >> ~/.namecoin/namecoin.conf
  * namecoind


## Etherium

- [Настройка ноды, кошелька и майнинга Эфириума (Ethereum) под Ubuntu x64 14.04.2](https://forum.bits.media/index.php?/blog/150/entry-356-nastroika-nody-koshelka-i-maininga-efiriuma-ethereum/)
- [Майнинг Ethereum (Эфириум) видеокартой.](http://xalabuda.ru/article/mayning-ethereum-efirium-videokartoy)
- [Как майнить Ethereum](http://itc.ua/blogs/kak-maynit-ethereum/)
- [Пошаговая инструкция по майнингу Ethereum для чайников! (с картинками)](https://proxy.crushus.com/forum.bits.media/index.php?/topic/21222-poshagovaia-instruktciia-po-mainingu-ethereum-dlia-chainiko/page-1)
- http://ethereum.stackexchange.com/questions/111/how-to-mine-ether-on-gnu-linux
- https://github.com/ethereum/go-ethereum/wiki/mining
- https://2ch.hk/cc/res/125482.html
- http://coin-lab.com/ethereum-glava-4-majning/


### Быстрая синхронизация с блокчейном

Если начинаете с самого начала, то:

    geth --fast --cache=1024 --jitvm

Если у вас уже есть немного блокчейна:

    geth --cache=1024 --jitvm

Если у вас есть немного блокчейна, и вы хотите с самого начала быструю синхронизацию, то:

    geth removedb
    geth --fast --cache=1024 --jitvm
    
Размер кеша зависит от количества вашего RAM, если много, то пробуйте более большие значения, например --cache=2048.

Ссылки:

- https://github.com/ethereum/homestead-guide/blob/master/source/network/connecting-to-the-network.rst#using-geth
- http://ethereum.stackexchange.com/questions/2853/ethereum-mining-after-fast-sync !!!
- http://ethereum.stackexchange.com/questions/1161/what-is-geths-fast-sync-and-why-is-it-faster !!!


### Запуск майнинга

Эту команду можно использовать под ssh:

    nohup geth --etherbase 0 --mine 2>> geth.log &

Также можно указать существующий аккаунт, на который будут начисляться эфиры:

    nohup geth --etherbase "0xd987b8520bf72af9521d96e7b20089daf5d994d6" --mine 2>> geth.log &

(see http://ethdocs.org/en/latest/mining.html)

Смотреть лог можно командой:

    tail -f geth.log
    
Майнинг на GPU:

https://github.com/ethereum/homestead-guide/blob/master/source/mining.rst


### Узнать баланс

https://github.com/ethereum/go-ethereum/wiki/Managing-your-accounts
