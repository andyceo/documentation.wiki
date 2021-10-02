## Запуск cron

Чтобы выполнить cron-задачи вручную, на хост-машине выполним (может быть полезно, когда крон-задачи давно не выполнялись, и по аяксу крон упирается в таймаут):

    sudo docker exec --user www-data <CONTAINER_ID> php cron.php

Настроим выполнение крон-задач через AJAX|WebCron|Cron (Cron - не работает в контейнере):

    sudo docker exec --user www-data <CONTAINER_ID> php occ background:<ajax|webcron|cron>

Важные задачи, которые выполняются в cron (это неточно, @todo проверить), и которые можно вызвать вручную:

    sudo docker exec --user www-data <CONTAINER_ID> php occ files:scan --all
    sudo docker exec --user www-data <CONTAINER_ID> php occ files:scan-app-data


## Обновление Nextcloud

- https://docs.nextcloud.com/server/15/admin_manual/maintenance/manual_upgrade.html


### Обновление в контейнере

- сначала надо поставить `sudo`:

        apt update
        apt install sudo

- перед работой с `occ`, надо включить режим обслуживания:

        sudo -u www-data php occ maintenance:mode --on

- потом можно запускать `occ`:

        sudo -u www-data php occ

- обновим индексы (можно делать при работающем Nextcloud) (обычно это все, что требуется при обновлении Nextcloud на следующую версию)

        sudo -u www-data php occ db:add-missing-indices

- обновим схему бд (надо делать при выключенном Nextcloud, может занять несколько часов, в зависимости от объема базы, но можно рискнуть и запустить на работающем экземпляре, особенно если объемы небольшие)

        sudo -u www-data php occ db:convert-filecache-bigint

- выключаем режим обслуживания:

        sudo -u www-data php occ maintenance:mode --off


## Перенос файлов и папки другому владельцу

- https://help.nextcloud.com/t/solved-transfer-ownership-of-individual-folder/24636


## Установка клиента Nextcloud на компьютер с Ubuntu

### Установка через обычные пакеты (предпочитаемый способ)

Этот метод работает начиная с Ubuntu Focal 20.04:

	sudo apt install nextcloud-desktop


### Установка через PPA

    sudo add-apt-repository ppa:nextcloud-devs/client
    sudo apt update
    sudo apt install nextcloud-client


### Установка через Snap

Надо раздать какие-то права, а то Nextcloud не может писать в папки (не разобрался).

    sudo apt install snapd
    sudo snap install nextcloud-client
