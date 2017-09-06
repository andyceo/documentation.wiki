Майнер: [XMR-Stak-CPU - Monero mining software](https://github.com/fireice-uk/xmr-stak-cpu)

Установить зависимости (для выполнения):

    sudo apt-get install libmicrohttpd-dev libssl-dev libhwloc-dev

Установить зависимости (для компилирования):

    sudo apt install libmicrohttpd-dev libssl-dev cmake build-essential libhwloc-dev

Скомпилить:

    cmake . -DCMAKE_LINK_STATIC=ON -DCMAKE_BUILD_TYPE=Release -DMICROHTTPD_ENABLE=OFF -DOpenSSL_ENABLE=OFF

или

    cmake . -DCMAKE_LINK_STATIC=ON -DCMAKE_BUILD_TYPE=Release -DMICROHTTPD_ENABLE=OFF

или

    cmake . -DCMAKE_LINK_STATIC=ON -DCMAKE_BUILD_TYPE=Release

или

    cmake .

Пул: https://minemonero.pro/

Статья: https://geektimes.ru/post/290811/

Веб-кошелек: https://mymonero.com/

Обменники: localmonero.co либо xmr.to+localbitcoins.net

рекомендую вам перед хардфорком монеры продавать аеон, и откупать через несколько дней, если уж так хочется. обычно о багах рассказывают сразу после хардфорка


Ссылки:

- http://monerobenchmarks.info/
- https://minemonero.pro/ru/#!/dashboard
- http://miningclub.info/threads/xmr-stak-cpu-nastrojka.4119/
- https://aeonmining.pro/#getting_started
- https://bitcointalk.org/index.php?topic=1754314.0
