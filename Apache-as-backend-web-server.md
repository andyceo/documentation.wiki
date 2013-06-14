**Инструкция проверена и работает в Ubuntu 10.04 LTS, Ubuntu 12.04 LTS.**


## Установка ##

```bash
sudo aptitude install apache2 libapache2-mod-rpaf
```


## Настройка модулей ##

Для нормальной работы, потребуются только следующие модули:

  1. [**alias**](http://httpd.apache.org/docs/2.2/mod/mod_alias.html) - для работы директивы `Alias` (@todo уточнить)
  2. [**authz_host**](http://httpd.apache.org/docs/2.2/mod/mod_authz_host.html) - для работы директив `Order`, `Allow`, `Deny`
  3. [**dir**](http://httpd.apache.org/docs/2.2/mod/mod_dir.html) - для работы директивы `DirectoryIndex`
  4. [**env**](http://httpd.apache.org/docs/2.2/mod/mod_env.html) - для работы директив `PassEnv`, `SetEnv`, `UnsetEnv`
  5. [**mime**](http://httpd.apache.org/docs/2.2/mod/mod_mime.html)
  6. [**reqtimeout**](http://httpd.apache.org/docs/2.2/mod/mod_reqtimeout.html) - для работы директивы `RequestReadTimeout`
  7. [**rewrite**](http://httpd.apache.org/docs/2.2/mod/mod_rewrite.html) - для работы директив RewriteXXX
  8. **rpaf** - для передачи настоящего IP-адреса
  9. [**status**](http://httpd.apache.org/docs/2.2/mod/mod_status.html|status) - для получения страницы со статусом веб-сервера (необязательно для работы приложений)

Также могут потребоваться, в зависимости от ваших нужд, следующие модули:

  * **php5** для PHP5
  * **python** для Python

Все остальные следует отключить.

```bash
sudo a2dismod auth_basic authn_file authz_default authz_groupfile authz_user autoindex cgi deflate negotiation setenvif
sudo a2enmod alias authz_host dir env mime php5 python reqtimeout rewrite rpaf status
```

### Ссылки ###

  * [Документация модулей в стандартной поставке Apache 2.2](http://httpd.apache.org/docs/2.2/mod/). В стандартной поставке отсутствуют модули `php5`, `python`, `rpaf`, а модуль `rewrite` отключен.
  * Описание некоторых модулей `Apache`:
    * http://www.test.graflekx.ru/news-109-page-1.html
    * http://compiling.ru/optimization/main-modules-apache/


## Настройка Apache ##

_Нужно изменять только те конфигурационные файлы, что описаны ниже! Если файла нет - значит создать. Пути к файлам заданы относительно основной папки с настройками `Apache` (обычно это `/etc/apache2`). Если про тот или иной файл ничего не сказано - значит оставить его как есть, без изменений._


### Файл конфигурации `httpd.conf` ###

```apache
ServerName localhost:8080

Timeout 5
KeepAlive Off

HostnameLookups Off
ServerTokens Prod
ServerSignature Off
ServerAdmin andyceo@yandex.ru

<Files ~ "^\.ht">
    Order allow,deny
    Deny from all
    Satisfy all
</Files>


###########Env module settings for nginx##########
<IfModule env_module>
    SetEnv force-no-vary
    SetEnv downgrade-1.0
</IfModule>
#############End Env for nginx settings###########


################MPM Settings Section##############
<IfModule mpm_prefork_module>
    StartServers          2
    MinSpareServers       2
    MaxSpareServers       5
    MaxClients           20
    MaxRequestsPerChild   0
</IfModule>

<IfModule mpm_worker_module>
    StartServers          2
    MinSpareThreads       5
    MaxSpareThreads      10
    ThreadsPerChild      25
    MaxClients           20
    MaxRequestsPerChild   0
</IfModule>

<IfModule mpm_event_module>
    StartServers          2
    MaxClients           20
    MinSpareThreads       5
    MaxSpareThreads      10
    ThreadsPerChild      25
    MaxRequestsPerChild   0
</IfModule>
################End of MPM Settings Section##############


###################RPAF Settings########################
<IfModule mod_rpaf.c>
    RPAFenable On
    RPAFsethostname On
    RPAFproxy_ips 127.0.0.1 еще.ip через.пробелы
    #RPAFheader X-Forwarded-For
</IfModule>
#################End RPAF Settings######################
```


### Файл конфигурации ports.conf ###

```apache
NameVirtualHost 127.0.0.1:8080
Listen 127.0.0.1:8080
```


### Файл конфигурации `sites-available/default` ###

```apache
<VirtualHost 127.0.0.1:8080>
    DocumentRoot /var/www

    <Directory />
        Options FollowSymLinks
        AllowOverride None
    </Directory>

    <Directory /var/www/>
        Options Indexes FollowSymLinks MultiViews
        AllowOverride None
        Order allow,deny
        Allow from all
    </Directory>

    ScriptAlias /cgi-bin/ /usr/lib/cgi-bin/
    <Directory "/usr/lib/cgi-bin">
        AllowOverride None
        Options +ExecCGI -MultiViews +SymLinksIfOwnerMatch
        Order allow,deny
        Allow from all
    </Directory>

    ErrorLog ${APACHE_LOG_DIR}/error.log
    # Possible values include: debug, info, notice, warn, error, crit, alert, emerg.
    LogLevel warn
    CustomLog ${APACHE_LOG_DIR}/access.log combined

    Alias /doc/ "/usr/share/doc/"
    <Directory "/usr/share/doc/">
        Options Indexes MultiViews FollowSymLinks
        AllowOverride None
        Order deny,allow
        Deny from all
        Allow from 127.0.0.0/255.0.0.0 ::1/128
    </Directory>

    <Location /apache_status>
        SetHandler server-status
        Order Allow,Deny
        Allow from all
    </Location>

</VirtualHost>
```


## Описание основных настроек ##

Скажем пару слов о самых важных директивах настройки Apache:

* [**ServerName**](http://httpd.apache.org/docs/2.2/mod/core.html#servername).
    Эта директива может быть как на уровне настройки сервера, так и на уровне <VirtualHost>. Сейчас нас интересует уровень сервера. На уровне самого сервера, она определяет доменное имя (или IP) компьютера, на котором запускается Apache. Т.е. какое доменное имя использовать Apache`у самому по себе, когда еще не задан ни один виртуальный хост.

    Директива нужна, чтобы настроить Apache на использование нужного нам доменного имени.

    Многие, наверняка встречались со следующей мозолящей глаза ошибкой:

        andyceo@dellicious:/etc/apache2$ sudo service apache2 restart
         * Restarting web server apache2
        apache2: Could not reliably determine the server's fully qualified domain name, using 127.0.1.1 for ServerName
         ... waiting ..apache2: Could not reliably determine the server's fully qualified domain name, using 127.0.1.1 for ServerName

        [ OK ]

    Здесь нужно знать о [FQDN](http://ru.wikipedia.org/wiki/FQDN). FQDN - это Fully Qualified Domain Name, "полностью определённое имя домена", иногда сокращается до "полное имя домена" - имя домена, не имеющее неоднозначностей в определении. Применительно к `Apache`, когда он стартует, то пытается определить, какой домен у компьютера, на котором он запускается, и делает это через `fallback DNS resolve`. Если он не может этого определить, то возникает вышеуказанная ошибка и Apache использует IP-адрес в качестве своего ServerName.

    Хорошую дискуссию об этой директиве и ошибке, вызываемой некорректным ее заданием на уровне сервера, ней можно почитать [тут](http://serverfault.com/questions/103426/apache2-could-not-reliably-determine-the-servers-fully-qualified-domain-name).

    Ну а теперь главное. Т.к. мы настраиваем Apache в качестве бекенда, то он не должен принимать запросы извне вообще, и следовательно, не должен откликаться на FQDN компьютера. Чтобы этого достичь, в файле конфигурации Apache ''/etc/apache2/httpd.conf'' в самом начале прописываем:

        ServerName localhost:8080

    Теперь эта директива задана корректно, а за то, чтобы Apache никуда не смотрел и ничего более не слушал, кроме localhost, как раз отвечает следующая рассматриваемая нами директива NameVirtualHost.

* [**NameVirtualHost**](http://httpd.apache.org/docs/2.2/mod/core.html#namevirtualhost)
    @todo: описание директивы


## Возможные проблемы ##

* При перезагрузке/старте Apache пишет: **`apache2: Could not reliably determine the server's fully qualified domain name, using 127.0.1.1 for ServerName`**
    Решение подробно описывается на этой странице в разделе "**Описание основных настроек**".
* При работе nginx как фронтенда и Apache как бекенда, на 403 и 404 страницах до начала html-документа выдаются какие-то цифры/буквы, длиной 4 символа. Эта проблема носит название **`nginx http 1.1 protocol reverse-proxy`**

  * [Как убрать мусор с 404 и 403 страниц drupal](http://bestblog.name/2010/08/kak-ubrat-musor-s-404-i-403-stranic-drupal/)
  * [Посторонние символы при посещении не существующих страниц](http://drupal.ru/node/25750)
  * [random hex characters when behind a proxy](http://drupal.org/node/355170)
  * [nginx to nginx proxy header problem.](http://www.ruby-forum.com/topic/180597)
  * [Замены для nginx (Web Sockets)](http://habrahabr.ru/blogs/webdev/96354/)
  * [Использование nginx как reverse-proxy для увеличения производительности сервера](http://www.linux.org.ru/news/doc/1404227)
  * [nginx не понимает chunked?](http://forum.searchengines.ru/archive/index.php/t-446551.html)


## Полезные ссылки ##

  * [Список директив Apache 2.x](http://httpd.apache.org/docs/2.2/mod/directives.html): здесь приводится список всех директив, которые доступны в стандартном дистрибутиве `Apache`. Для каждой директивы даётся краткое описание, а смысл всех терминов, использованных при этом, можно найти в Глоссарии терминов. Также доступно Краткое руководство по директивам, в котором приводится суммарная информация по всем директивам.
  * [Хорошая подборка статей про Apache](http://compiling.ru/tag/apache/)
  * [Оптимизация производительности Apache](http://greenmice.info/ru/node/98)
  * http://www.bog.pp.ru/work/apache2.html
