**Инструкция действительна для Ubuntu 14.04.**

Данная страница описывает оптимальную конфигурацию веб-сервера Nginx в Ubuntu, когда он используется в качестве единственного, основного веб-сервера вместе с `php-fpm`.

php.ini:

cgi.fix_pathinfo=1


/etc/nginx/sites-available/default or /etc/nginx/nginx.conf


location ~ \.php$ {
  fastcgi_split_path_info ^(.+\.php)(/.+)$;
  
  # # With php5-cgi alone:
  # fastcgi_pass 127.0.0.1:9000;
  
  # # With php5-fpm:
  fastcgi_pass unix:/var/run/php5-fpm.sock;
  fastcgi_index index.php;
  include fastcgi_params;
}

Ссылки:

- http://help.ubuntu.ru/wiki/nginx-phpfpm
