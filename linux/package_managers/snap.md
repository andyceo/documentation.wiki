## Ссылки

- [Snapcraft - основной репозиторий snap-пакетов](https://snapcraft.io)
- [Основные команды и возможности](https://snapcraft.io/docs/getting-started)


## Основные команды

- посмотреть версию: `snap version`
- найти пакет: `snap find "media player"`
- показать информацию о пакете: `snap info vlc`
- установить snap-пакет: `sudo snap install vlc`
- установить пакет из канала `edge`: `sudo snap install --channel=edge vlc`
- поменять канал уже установленному пакету: `sudo snap switch --channel=stable vlc`
- показать список установленных пакетов: `snap list`
- обновить установленный пакет: `sudo snap refresh vlc`
- обновить пакет из канала `beta`: `sudo snap refresh --channel=beta vlc`
- удалить пакет: `sudo snap remove vlc`
- удалить пакет и все его системные, пользовательские файлы и конфигурацию: `sudo snap remove vlc --purge`
- удалить кеш `snapd` можно в любой момент, не останавливая сервис: `sudo rm -rf /var/lib/snapd/cache/*`
