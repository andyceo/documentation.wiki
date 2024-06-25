На этой странице описаны возможные проблемы при работе веб-серверов и их возможные решения.

* При перезагрузке/старте Apache пишет:

        apache2: Could not reliably determine the server's fully qualified domain name, using 127.0.1.1 for ServerName

    Решение подробно описывается на странице **"[Описание основных настроек Apache](Apache Main Settings)"**, см. директиву **"ServerName"**.

* При работе nginx как фронтенда и Apache как бекенда, на 403 и 404 страницах до начала html-документа выдаются какие-то цифры/буквы, длиной 4 символа. Эта проблема носит название **nginx http 1.1 protocol reverse-proxy**. Дополнительную информацию можно найти по ссылкам:
    * [Как убрать мусор с 404 и 403 страниц drupal](http://bestblog.name/2010/08/kak-ubrat-musor-s-404-i-403-stranic-drupal/)
    * [Посторонние символы при посещении не существующих страниц](http://drupal.ru/node/25750)
    * [random hex characters when behind a proxy](http://drupal.org/node/355170)
    * [nginx to nginx proxy header problem.](http://www.ruby-forum.com/topic/180597)
    * [Замены для nginx (Web Sockets)](http://habrahabr.ru/blogs/webdev/96354/)
    * [Использование nginx как reverse-proxy для увеличения производительности сервера](http://www.linux.org.ru/news/doc/1404227)
    * [nginx не понимает chunked?](http://forum.searchengines.ru/archive/index.php/t-446551.html)
