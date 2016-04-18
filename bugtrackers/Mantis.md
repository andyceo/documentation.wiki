## Ставим Мантис ##

- Устанавливаем нужный релиз в нужную папку:

        git clone git://mantisbt.org/mantisbt.git mantis.ruware.com
        cd mantis.ruware.com
        git pull
        git checkout release-1.2.5

- Для корректной работы плагина построения графиков нужно установить в Ubuntu пакет `msttcorefonts`:

        sudo aptitude install msttcorefonts


## Обновляем Мантис
 
- Выполнить:

        cd mantis.ruware.com
        git pull
        git checkout release-1.2.5

- Удостовериться, что после обновления существует папка `admin`. Если она была удалена в прошлом процессе установки/обновления, можно выполнить откат всех локальных изменений в репозитории, и она вернется:

        git checkout -f

- Зайти на http://mantis.ruware.com/admin/install.php

- Нажать Update. Ошибок быть не должно

- Проверить: http://mantis.ruware.com/admin/check.php

- Удалить папку `admin`


## Ссылки ##
* [Посмотреть GIT-репозиторий Мантиса через HTTP](http://git.mantisbt.org/?p=mantisbt.git;a=summary)
* [Upgrading Mantis](http://www.mantisbt.org/manual/manual.installation.upgrading.php)
