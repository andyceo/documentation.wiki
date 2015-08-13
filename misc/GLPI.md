## Установка

1. Устанавливаем LAMP (Linux-Apache-MySQL-PHP); для работы GLPI нужен веб сервер и mysql

        sudo tasksel install lamp-server
    
    При установке будет запрошен пароль для создания администратора БД MySQL.

2. Устанавливаем glpi

        sudo aptitude install glpi

    Соглашаемся настроить БД сразу (указываем root-пароль для mysql из пункта выше)
    
    Проверяем, переходя по ссылке: http://ip_сервера/glpi

    Логин: glpi

    Пароль: glpi

3. Устанавливаем плагин `fusioninventory`

    версию fusion inventory выбирал путём проб из [каталога версий fusion inventory](http://forge.fusioninventory.org/projects/fusioninventory-for-glpi/files)

    у меня заработала сразу версия  0.84+3.5

        wget http://forge.fusioninventory.org/attachments/download/1665/fusioninventory-for-glpi_0.84+3.5.tar.gz

        sudo tar xzvf  fusioninventory-for-glpi_0.84+3.5.tar.gz

далее перемещаем папку fusioninventory в папку `/glpi/plugins`

у меня это `/usr/share/glpi/`

Проверяем структуру папок, она должна выглядеть так:

              |--- glpi
              |--- plugins
                    |--- fusioninventory
                          |--- fusioninventory
                          |     |--- index.php
                          |     |--- hook.php
                          |     |--- front
                          |     |--- inc
                          |
                          |--- fusininventory
                          |     |--- ...
                          |
                          |--- fusinvsnmp
                          |--- ...
    etc… 

Заходим в GLPI под админским аккаунтом, меню

>  «настройки» -> «дополнения» -> в поле «FusionInventory» -> «обновить/установить» -> «включить».

Теперь необходимо загрузить и установить программу-клиент, которая собирает информацию с компьютеров и передаёт её на сервер.

Заходим на 

> http://prebuilt.fusioninventory.org/stable/windows-i386/
 
Выбираем последнюю версию клиента. Его необходимо установить на все компьютеры, с которых планируется сбор информации.

В поле «Servers addresses» указываем путь к нашему серверу и добавляем к нему путь к плагину fusioninventory:

> http://ip_address/glpi/plugins/fusioninventory

Логин и пароль я сделал info/info (сделал учётную запись в GLPI (обычный пользователь))

Заходим в 

> ip_address/glpi => Дополнения => FusionInventory => Управления агентами 

и видим там наши компьютеры.

**Источники.**

* http://help.ubuntu.ru/wiki/glpi
* http://kryuchkov62.blogspot.ru/2013/07/glpi-fusioninventory-ubuntu-server-1204_3.html
* http://help.ubuntu.ru/wiki/lamp
