Установка и настройка nginx в качестве проксирующего сервера (frontend)

**Инструкция проверена и работает в Ubuntu 10.04 LTS, Ubuntu 12.04 LTS.**

## Установка ##

```bash
sudo aptitude install nginx-naxsi
```


## Настройка Nginx ##

_Нужно изменять только те конфигурационные файлы, что описаны ниже! Если файла нет - значит создать. Пути к файлам заданы относительно основной папки с настройками `nginx` (обычно это `/etc/nginx`). Если про тот или иной файл ничего не сказано - значит оставить его как есть, без изменений._


### Файл конфигурации proxy_params ###

```nginx
proxy_set_header        Host            $host;
proxy_set_header        X-Real-IP       $remote_addr;
proxy_set_header        X-Forwarded-For $proxy_add_x_forwarded_for;

proxy_redirect          off;
proxy_connect_timeout   10s;
proxy_send_timeout      20s;
proxy_read_timeout      90s;
proxy_buffers           32 4k;
```


### Файл конфигурации nginx.conf ###

```nginx
user                    www-data;
worker_processes        4;
pid                     /var/run/nginx.pid;
error_log               /var/log/nginx/error.log;

events {
    use epoll;
    worker_connections  2048;
    multi_accept        on;
}

http {
    ##
    # Basic Settings
    ##

    sendfile                            on;
    tcp_nopush                          on;
    tcp_nodelay                         on;
    keepalive_timeout                   2m;
    types_hash_max_size                 2048;
    server_names_hash_bucket_size       64;
    server_name_in_redirect             off;

    index                               index.html index.php;
    include                             /etc/nginx/mime.types;
    default_type                        application/octet-stream;

    client_header_timeout               3m;
    client_body_timeout                 3m;
    send_timeout                        3m;

    client_max_body_size                50m;
    client_body_buffer_size             128k;



    ##
    # Logging Settings
    ##

    access_log  off;
    # access_log /var/log/nginx/access.log;
    error_log   /var/log/nginx/error.log;



    ##
    # Gzip Settings
    ##

    gzip                on;
    gzip_disable        "msie6";
    # gzip_disable       "MSIE [1-6]\.(?!.*SV1)";
    gzip_vary           on;
    gzip_proxied        any;
    gzip_comp_level     6;
    gzip_buffers        32 4k;
    gzip_http_version   1.1;
    gzip_types text/plain text/css application/json application/x-javascript text/xml application/xml application/xml+rss text/javascript;



    ##
    # nginx-naxsi config
    ##
    # Uncomment it if you installed nginx-naxsi
    ##

    include /etc/nginx/naxsi_core.rules;



    ##
    # Proxy Settings
    ##

    include /etc/nginx/proxy_params;
    upstream backend {
        server 127.0.0.1:8080;
    }



    ##
    # Virtual Host Configs
    ##

    include /etc/nginx/conf.d/*.conf;
    include /etc/nginx/sites-enabled/*;
}
```


### Файл конфигурации sites-available/default ###

```nginx
server {
        listen   80 default;
        server_name  localhost;

        access_log  /var/log/nginx/localhost.access.log;

        location / {
                root   /var/www/nginx-default;
                index  index.html index.htm;
        }

        location /doc {
                root   /usr/share;
                autoindex on;
                allow 127.0.0.1;
                deny all;
        }

        location /images {
                root   /usr/share;
                autoindex on;
        }



        #
        # Location to get the Nginx status
        # Only available with http://wiki.nginx.org/HttpStubStatusModule
        #
        #location /nginx_status {
                #stub_status on;
                #access_log off;
                #allow 127.0.0.1;
                #deny all;
        #}



        #
        # Location to get the Apache (backend) status
        #
        location /apache_status {
                proxy_pass http://backend;
                access_log off;
                #allow 127.0.0.1;
                #deny all;
        }



        #error_page  404  /404.html;

        # redirect server error pages to the static page /50x.html
        #
        #error_page   500 502 503 504  /50x.html;
        #location = /50x.html {
        #       root   /var/www/nginx-default;
        #}

        # proxy the PHP scripts to Apache listening on 127.0.0.1:80
        #
        #location ~ \.php$ {
                #proxy_pass   http://127.0.0.1;
        #}

        # pass the PHP scripts to FastCGI server listening on 127.0.0.1:9000
        #
        #location ~ \.php$ {
                #fastcgi_pass   127.0.0.1:9000;
                #fastcgi_index  index.php;
                #fastcgi_param  SCRIPT_FILENAME  /scripts$fastcgi_script_name;
                #includefastcgi_params;
        #}

        # deny access to .htaccess files, if Apache's document root
        # concurs with nginx's one
        #
        location ~ /\.ht {
                deny  all;
        }
}


# another virtual host using mix of IP-, name-, and port-based configuration
#
#server {
#listen   8000;
#listen   somename:8080;
#server_name  somename  alias  another.alias;

#location / {
#root   html;
#index  index.html index.htm;
#}
#}


# HTTPS server
#
#server {
#listen   443;
#server_name  localhost;

#ssl  on;
#ssl_certificate  cert.pem;
#ssl_certificate_key  cert.key;

#ssl_session_timeout  5m;

#ssl_protocols  SSLv2 SSLv3 TLSv1;
#ssl_ciphers  ALL:!ADH:!EXPORT56:RC4+RSA:+HIGH:+MEDIUM:+LOW:+SSLv2:+EXP;
#ssl_prefer_server_ciphers   on;

#location / {
#root   html;
#index  index.html index.htm;
#}
#}
```

## Ссылки ##

  * http://sysoev.ru/nginx/links.html
  * http://greenmice.info/ru/node/115
  * http://adw0rd.ru/2009/nginx-and-apache-install/
  * http://www.zalas.eu/setting-up-a-php-development-environment-with-nginx-on-ubuntu-1004