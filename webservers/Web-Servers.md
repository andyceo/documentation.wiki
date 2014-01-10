Есть несколько сценариев разворачивания веб-сервера.

1. ****. Данная страница описывает оптимальную конфигурацию веб-сервера Apache2 в Ubuntu, когда он используется в качестве единственного, основного веб-сервера.
2. **nginx_standalone**: Nginx как единственный сервер (standalone)
3. **nginx_apache**: Nginx как проксирующий сервер (frontend), Apache как бекенд (backend)
    1. [Установка Apache как backend](Apache as backend web server)
    2. [Установка nginx как frontend](Nginx as frontend web server)
4. **varnish_apache**: Varnish как проксирующий сервер (frontend), Apache как бекенд (backend)


Также полезные страницы на эти темы:

* [Описание основных настроек Apache](Apache Main Settings)
* [Возможные проблемы в работе веб-серверов](Web Server Main Troubleshooting)