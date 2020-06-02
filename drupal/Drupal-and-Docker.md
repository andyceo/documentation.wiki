sudo docker run --rm -p 8090:80 --network databases_mysql -v drupal-sites:/var/www/html/sites drupal:8.8-apache

установить друпал через браузер

остановить контейнер

запустить контейнер как:

sudo docker run -d \
    -v drupal-modules:/var/www/html/modules \
    -v drupal-profiles:/var/www/html/profiles \
    -v drupal-sites:/var/www/html/sites \
    -v drupal-themes:/var/www/html/themes \
    drupal:8.8-apache
