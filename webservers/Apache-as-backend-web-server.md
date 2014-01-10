**Инструкция действительна для Ubuntu 13.10 и Apache 2.4.**


## Установка необходимых модулей ##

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
  8. [**rpaf**](http://stderr.net/apache/rpaf/) - для передачи настоящего IP-адреса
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

*Нужно изменять только те конфигурационные файлы, что описаны ниже! Если файла нет - значит создать. Пути к файлам заданы относительно основной папки с настройками `Apache` (обычно это `/etc/apache2`). Если про тот или иной файл ничего не сказано - значит оставить его как есть, без изменений.*

1. Скопировать файл `backend.conf` в `/etc/apache2/conf-available`
2. Подключить конфигурацию

        sudo a2enconf backend

3. В файле `ports.conf` изменить Listen и NameVirtualHost *(deprecated!)* на те ip и порты, куда вы определили. Обычно ограничивают апач так, чтобы он принимал запросы только с локалхоста:

        NameVirtualHost 127.0.0.1:8080 # deprecated
        Listen 127.0.0.1:8080

4. В файле `/etc/apache2/sites-available/000-default.conf` изменить VirtualHost в соответствии с предыдущим пунктом про `ports.conf`. Например, сделать так:

        <VirtualHost 127.0.0.1:8080>
        
        ...
        
        </VirtualHost>
        
5. Перезапустить Apache

        sudo service apache2 restart


### Файл конфигурации `backend.conf` ###

```apache
ServerName localhost

Timeout 5
KeepAlive Off
MaxKeepAliveRequests 16
KeepAliveTimeout 4
HostnameLookups Off
ServerTokens Prod
ServerSignature Off
ServerAdmin andyceo@yandex.ru


################MPM Settings Section##############
<IfModule mpm_prefork_module>
    StartServers          2
    MaxClients           20
    MinSpareServers       2
    MaxSpareServers       5
    MaxRequestsPerChild   0
</IfModule>

<IfModule mpm_worker_module>
    StartServers          2
    MaxClients           20
    MinSpareThreads       5
    MaxSpareThreads      10
    ThreadsPerChild      25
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



###########################################################
################## BACKEND-ONLY SECTION ###################
###########################################################

###########Env module settings for nginx##########
<IfModule env_module>
    SetEnv force-no-vary
    SetEnv downgrade-1.0
</IfModule>
#############End Env for nginx settings###########


###################RPAF Settings#########################
<IfModule mod_rpaf.c>
    RPAFenable On
    RPAFsethostname On

    # You can use multiple ips, list them with space delinmiter:
    # RPAFproxy_ips 127.0.0.1 192.162.0.1
    RPAFproxy_ips 127.0.0.1

    #RPAFheader X-Forwarded-For
</IfModule>
#################End RPAF Settings######################
```


## Полезные ссылки ##

  * [Список директив Apache 2.x](http://httpd.apache.org/docs/2.2/mod/directives.html): здесь приводится список всех директив, которые доступны в стандартном дистрибутиве `Apache`. Для каждой директивы даётся краткое описание, а смысл всех терминов, использованных при этом, можно найти в Глоссарии терминов. Также доступно Краткое руководство по директивам, в котором приводится суммарная информация по всем директивам.
  * [Хорошая подборка статей про Apache](http://compiling.ru/tag/apache/)
  * [Оптимизация производительности Apache](http://greenmice.info/ru/node/98)
  * http://www.bog.pp.ru/work/apache2.html
