## Установка

**Протестировано на Ubuntu 22.04**

Предполагается, что система чистая, и на ней ничего еще не установлено из экосистемы Javascript.

1. Сначала установим NodeJS+npm через удаленный скрипт [`n`](https://github.com/tj/n) (менеджер локальных NodeJs):

        sudo su
        curl -fsSL https://raw.githubusercontent.com/tj/n/master/bin/n | bash -s lts

    После этого будут доступны `node` и `npm` (`npx`):

        node --version
        npm --version
        npx --version

    NodeJS будет установлена в `/usr/local/n`, а пакет `npm` (`npx`) будет установлен в `/usr/local/lib/node_modules`

2. Потом можно обновить пакет `npm`:

        sudo npm install -g npm

3. А потом можно установить менеджер локальных NodeJS `n` с помощью `npm`:

        sudo npm install -g n

В процессе работы от пользователя `root` будет создаваться папка `/root/.npm`, которую можно удалять для экономии места.


## Разное

- [Хороший туториал после Hello World](https://closebrace.com/tutorials/2017-03-02/the-dead-simple-step-by-step-guide-for-front-end-developers-to-getting-up-and-running-with-nodejs-express-and-mongodb)
