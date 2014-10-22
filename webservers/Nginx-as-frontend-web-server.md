Установка и настройка nginx в качестве проксирующего сервера (frontend)

**Инструкция проверена и работает в Ubuntu 10.04 LTS, Ubuntu 12.04 LTS.**

## Установка ##

```bash
sudo aptitude install nginx-naxsi
```


## Настройка Nginx ##

Нужно изменять только следующие конфигурационнные файлы: [nginx.conf](webservers/config/nginx/nginx.conf), [proxy_params](webservers/config/nginx/proxy_params), [default](webservers/config/nginx/default). Если файла нет - значит создать. Пути к файлам заданы относительно основной папки с настройками `nginx` (обычно это `/etc/nginx`). Если про тот или иной файл ничего не сказано - значит оставить его как есть, без изменений.


## Ссылки ##

  * http://sysoev.ru/nginx/links.html
  * http://greenmice.info/ru/node/115
  * http://adw0rd.ru/2009/nginx-and-apache-install/
  * http://www.zalas.eu/setting-up-a-php-development-environment-with-nginx-on-ubuntu-1004