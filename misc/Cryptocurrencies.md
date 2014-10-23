# PrimeCoin #
  * wget http://sourceforge.net/projects/primecoin/files/0.1.2/primecoin-0.1.2-linux.tar.gz/download -O primecoin.tar.gz
  * tar -xzvf primecoin.tar.gz
  * Rename extracted folder to primecoin
  * sudo mv primecoin/bin/64/primecoind /usr/local/bin/primecoind
  * touch /home/andyceo/.primecoin/primecoin.conf
  * run `primecoind --daemon`
  * follow the instructions: set username and apssword to /home/andyceo/.primecoin/primecoin.conf

# NameCoin #

  * wget -O /tmp/namecoin.tgz http://dot-bit.org/files/namecoin_linux`getconf LONG_BIT`.tgz
  * tar xfz /tmp/namecoin.tgz
  * sudo mv namecoind /usr/local/bin/namecoind
  * NMCPASS=`openssl rand -base64 15` printf "rpcuser="$USER"\nrpcpassword="$NMCPASS >> ~/.namecoin/namecoin.conf
  * namecoind
