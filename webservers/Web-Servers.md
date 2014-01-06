Есть несколько сценариев разворачивания веб-сервера.

1. [Apache как единственный сервер (standalone)](Apache as standalone web server): **apache_standalone**
2. Nginx как единственный сервер (standalone): **nginx_standalone**
3. Nginx как проксирующий сервер (frontend), Apache как бекенд (backend): **nginx_apache**
    1. [Установка Apache как backend](Apache as backend web server)
    2. [Установка nginx как frontend](Nginx as frontend web server)
4. Varnish как проксирующий сервер (frontend), Apache как бекенд (backend): **varnish_apache**


Также полезные страницы на эти темы:

* [Описание основных настроек Apache](Apache Main Settings)
* [Возможные проблемы в работе веб-серверов](Web Server Main Troubleshooting)