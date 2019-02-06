## Обновление

- https://docs.nextcloud.com/server/15/admin_manual/maintenance/manual_upgrade.html


### Обновление в контейнере

- сначала надо поставить `sudo`:

        apt update
        apt install sudo

- потом можно запускать `occ`:

        sudo -u www-data php occ

- обновим индексы (можно делать при работающем Nextcloud)

        sudo -u www-data php occ db:add-missing-indices

- обновим схему бд (надо делать при выключенном Nextcloud, может занять несколько часов, в зависимости от объема базы, но можно рискнуть и запустить на работающем экземпляре, особенно если объемы небольшие)

        sudo -u www-data php occ db:convert-filecache-bigint


## Перенос файлов и папки другому владельцу

- https://help.nextcloud.com/t/solved-transfer-ownership-of-individual-folder/24636


## Установка через PPA

    sudo add-apt-repository ppa:nextcloud-devs/client
    sudo apt update
    sudo apt install nextcloud-client

## Установка через Snap

    sudo apt install snapd
    sudo snap install nextcloud-client
