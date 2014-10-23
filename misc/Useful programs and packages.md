====== Полезные программы и утилиты (ПО) для Ubuntu ======


===== Устанавливаем Ubuntu 10.04 на хостинг Netdirekt =====

  - читаем ссылку и просветляемся: http://sartelekom.ru/Rezhim-vosstanovleniya-servera-Rescue.html
  - Ставим весь необходимый софт: nginx+Apache+mysql+php5 и т.п.


==== Программы ====

  - Можно поиметь частично переведенную русскую документацию: <code bash>sudo aptitude install manpages-ru</code>
  - Аналогом виндовой программы ''tracert'', в Ubuntu является ''traceroute'' <code bash>sudo aptitude install traceroute
traceroute example.com</code>
  - Можно поставить советы по использованию сервера Ubuntu: <code bash>sudo aptitude install fortunes-ubuntu-server</code> Затем можно вызвать случайный совет так: <code bash>/usr/bin/ubuntu-server-tip</code>
  - Программа iftop, позволяющая в реальном времени отслеживать соединения на сервере: <code bash>sudo aptitude install iftop</code> Затем можно вызвать так: <code bash>sudo iftop</code>
  - Google Earth: <code bash>
Depends: ttf-dejavu | ttf-bitstream-vera | msttcorefonts, ia32-libs (>= 20080808), lib32gcc1 (>= 1:4.1.1), lib32stdc++6 (>= 4.1.1), lib32z1 (>= 1:1.1.4), libc6-i386 (>= 2.0), libc6-i386 (>= 2.1.3), libc6-i386 (>= 2.2), libc6-i386 (>= 2.3), libc6-i386 (>= 2.3.2), libc6-i386 (>= 2.4) , lib32nss-mdns
Description: Google Earth, a 3D map/planet viewer
 Package built with googleearth-package.
dpkg-deb: сборка пакета googleearth в файл ./googleearth_6.0.1.2032+0.5.7-1_amd64.deb.

Depends:
sudo aptitude install ttf-dejavu ttf-bitstream-vera msttcorefonts ia32-libs lib32gcc1 lib32stdc++6 lib32z1 libc6-i386 lib32nss-mdns

sudo aptitude install lsb-core

sudo aptitude purge googleerath
</code>Или просто установить его из этой ссылки medibuntu: http://packages.medibuntu.org/pool/non-free/g/googleearth/googleearth_5.1.3533.1731-0medibuntu1_amd64.deb. Или, что еще проще, перейти на [[http://www.google.com/intl/en/earth/index.html|страницу Google Earth]], выбрать английский язык (это важно!) и скачать deb- или rpm-пакет и спокойно установить. Если выбран русский язык, то вместо deb-пакета скачивается bin-файл.
  - Программы визуального сравнения файлов: <code bash>sudo aptitude install meld diffuse</code>
  - Программа управления монтированием дисков, томов: <code bash>sudo aptitude install mountmanager</code>. Инфа по программе: http://habrahabr.ru/tag/mountmanager/

**Полезные ссылки:**
  * http://www.ubuntomania.ru/internet/other/410.html
  * http://www.ubuntomania.ru/multimedia/codecs-and-formats/401-installation-medibuntu.html
 
  - EiskaltDC++ настройка магнет-ссылок:<code bash>
gconftool-2 -t string -s /desktop/gnome/url-handlers/magnet/command "eiskaltdcpp %s"

gconftool-2 -s /desktop/gnome/url-handlers/magnet/needs_terminal false -t bool

gconftool-2 -t bool -s /desktop/gnome/url-handlers/magnet/enabled true
</code>Выполнять надо из-под текущего пользователя (не из-под рута!). [[http://blog.8bit.homeunix.org/index.php?blog/show/%D0%9F%D0%B5%D1%80%D0%B5%D0%BD%D0%B0%D0%BF%D1%80%D0%B0%D0%B2%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5-magnet-%D1%81%D1%81%D1%8B%D0%BB%D0%BE%D0%BA-%D0%B2-Eiskalt-DC%2B%2B.html|Источник]].


Dotdeb.org project: использование в Ubuntu

Новые репозитории:

<code bash>
deb http://packages.dotdeb.org squeeze all
deb-src http://packages.dotdeb.org squeeze all
</code>

Полезные ссылки:
  * http://www.dotdeb.org/
  * http://www.dotdeb.org/2011/01/11/php-5-3-5-now-for-squeeze/
  
  

====== Список различных PPA и недостающие пакеты в Ubuntu ======
 
PPAs от Брайана Мерсера (https://launchpad.net/~brianmercer)
  * https://launchpad.net/~brianmercer/+archive/drush
  * https://launchpad.net/~brianmercer/+archive/php5-xhprof

PPA от разработчика phpmyadmin Michal Čihař (https://launchpad.net/~nijel):
  * https://launchpad.net/~nijel/+archive/phpmyadmin

Sphinxsearch

Taskcoach

GTK Sunlight Wallpaper (конфликтует с ImageMagick)

Skype Call recorder

Y PPA Manager

0AD (игра)



====== Установка Oracle SQL Developer на Ubuntu 10.10 ======


  - Скачать RPM-пакет SQL Developer`а с сайта Oracle: http://www.oracle.com/technetwork/developer-tools/sql-developer/downloads/index.html
      Для этого, возможно, придется там сначала зарегистрироваться.
  - Установить в Ubuntu утилиту alien: <code bash>sudo aptitude install alien</code>
  - Перейти в папку, где лежит скачанный RPM-файл SQL Developer'а: <code bash>cd ~/Downloads</code>
  - Выполнить там: <code bash>sudo alien --scripts sqldeveloper*.rpm</code> После этого в этой же папке будет лежать готовый для установки deb-пакет.
  - Открыть папку в Nautilus и открыть файл. Будет предложено установить программу. Установить. Или так: <code bash>sudo dpkg -i sqldeveloper*.deb</code>
  - Если попытаться запустить программу, то будет выдано примерно следующее:<code bash>
$ sqldeveloper 

Oracle SQL Developer
 Copyright (c) 1997, 2009, Oracle and/or its affiliates.All rights reserved. 

Type the full pathname of a J2SE installation (or Ctrl-C to quit), the path will be stored in ~/.sqldeveloper/jdk

</code> Нужно создать директорию для настроек в профиле пользователя и файл jdk, содержащий строку пути до JDK. Делаем:
    - Создаем папку и файл: <code bash>
mkdir ~/.sqldeveloper
touch ~/.sqldeveloper/jdk
</code>
    - Узнаем путь до Java jdk или sdk: <code bash>ls /usr/lib/jvm/</code> Путь обычно будет такой: ''/usr/lib/jvm/java-6-openjdk''
    - Вставляем в файл этот путь: <code bash>nano ~/.sqldeveloper/jdk</code>
  - Программа будет доступна из меню "Приложения->Программирование->SQL Developer". Запустить оттуда (или из терминала ''sqldeveloper'') и радоваться.

**Ссылки:**

  * http://samushka.blogspot.com/2009/04/installing-oracle-sql-developer-on.html