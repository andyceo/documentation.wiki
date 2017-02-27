## Установка ##

Скачиваем, распаковываем в `/opt/PhpStorm`, проставляем директории `/opt/PhpStorm` - права drwxr-xr-x, и владельца и группу - вашего linux-пользователя. Далее, нужно внимательно посмотреть, какие папки использует PhpStorm для кеша и хранения конфигов (см. `/opt/PhpStorm/bin/idea.properties`), и создать симлинки этих папок на быстрый SSD-диск.

## Клавиатурные сочетания ##

- `Ctrl-E` - последние открытые файлы
- `Ctrl-Q` (когда курсор на имени метода) - документация по методу
- `Ctrl-H` (когда курсор на имени класса или интерфейса) - история наследования
- `Ctrl-Shift-N` - найти и открыть вводимый файл
- `Ctrl-Shift-Alt-N` - найти и открыть вводимую функцию/класс/интерфейс/etc
- `Ctrl-Shift-A` - найти настройку/действие (показывает ассоциированную горячую клавишу)
- `Alt-F12` - открыть/закрыть терминал

## Настройка Xdebug ##

### Подготовка ###

1. Установить на сервере с php и исходным отлаживаемым кодом отладчик Xdebug в виде расширения для PHP:

        sudo aptitude install php5-xdebug

2. Настроим расширение php5-xdebug. Для этого создайте файл `/etc/php5/conf.d/xdebug.ini`, содержащий следующий конфиг:

        xdebug.profiler_enable_trigger=1
        xdebug.trace_enable_trigger=1
        xdebug.remote_enable = 1

        ; Enable that on server if you want remote debug
        ;xdebug.remote_connect_back=On

        xdebug.idekey="PHPSTORM"
        xdebug.trace_format=1

3. Перезапустите Apache:

        sudo service apache2 restart

4. Настроим PhpStorm: Выбираем пункт меню `Run -> Edit Configurations`, там жмем `+`, выбираем `PHP Remote Debug`, настраиваем сервер, указываем xdebug-тег, указанный в конфигурации `xdebug.ini` в настройке `xdebug.idekey="PHPSTORM"`. Добавляем сервер.

5. Настроим свой рабочий браузер: зайдите на [страницу создания букмарклетов](http://www.jetbrains.com/phpstorm/marklets/) для браузеров и сгенерируйте необходимые ссылки, после чего переместите их в закладки.

### Использование ###

1. Start listen debugger port

2. Place breakpoints

3. Browser - click on bookmarklet. execution will stop on first reached breakpoint.

### Ссылки ###

* http://xdebug.org/docs/remote
* http://www.jetbrains.com/phpstorm/marklets/
* http://confluence.jetbrains.com/display/PhpStorm/Zero-configuration+Web+Application+Debugging+with+Xdebug+and+PhpStorm#Zero-configurationWebApplicationDebuggingwithXdebugandPhpStorm-4.Activatedebuggeronserver
* [Шпаргалка по клавиатурным сокращениям (англ.)](http://www.jetbrains.com/phpstorm/documentation/PhpStorm_ReferenceCard.pdf)
* [PhpStorm — повышаем производительность (клавиатурные сокращения). Часть 1](http://habrahabr.ru/post/212077/)
* [PhpStorm — повышаем производительность (плагины и темы оформления). Часть 2](http://habrahabr.ru/post/212153/)
* [Делаем Git Bash в качестве терминала в PhpStorm в Windows](http://bobsguides.com/blog.html/2014/10/23/git-bash-inside-phpstorm/)
* Сервер лицензий: http://idea.qinxi1992.cn
* локальный сервак активации сделан под винду только: http://blog.lanyus.com/archives/174.html
* [Configuring PHPStorm (on Drupal.org)](https://www.drupal.org/docs/develop/development-tools/configuring-phpstorm)


## Лечение глюков и тонкая настройка ##

Если пропадают окошки автодополнения - то нужно файлы

        bin/phpstorm.vmoptions
        bin/phpstorm64.vmoptions

дополнить опцией:

        -Dide.expansion.hints.enabled=false

См.:

- http://stackoverflow.com/questions/23469430/phpstorm-autocompletion-dialogs-disappear-in-awesome-wm-xmonad
- http://youtrack.jetbrains.com/issue/IDEA-101072
