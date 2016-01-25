## Опции

- `--stats`: данная опция после завершения синхронизации выводит суммарную статистику.
- `--progress`: показать прогресс во время передачи данных с одной машины на другую, отображает файлы и время, оставшееся до завершения передачи
- `--max-size='200k'`: будет передавать только те файлы, которые равны или меньше, чем 200k
- `--bwlimit=100`: предел пропускной способности при передаче данных от одной машины к другой машине, эта опция помогает нам ограничить пропускную способность IO
- `--dry-run`: не будет делать каких изменений, только  выполнит прогон команды и покажет вывод команды
- `--remove-source-files`: автоматически удалит все переданные файлы с сервера-источника
- `--delete`: удаляет файлы, которые не существуют в каталоге-источнике, но существуют в каталоге-приемнике
- `--include 'R*'`, `--exclude '*'`: синхронизирует только те файлы и директории, которые начинается с `R`, и исключает все другие файлы и директории
- `--inplace` - если указано, то `rsync` не создает временный файл при копировании. Поведение по умолчанию - `rsync` создает временный файл перед тем, как обновить старый файл на приемнике. Это дает некоторую степень безопасности: когда передача будет прервана, существующий файл на приемнике останется нетронутым. `--inplace` переопределяет это поведение и говорит `rsync` обновить существующий файл напрямую. При этом вы имеете риск получить битый файл на машине-приемнике, в случае, если передача будет прервана.

Полный список параметров с описанием на русском языке можно посмотреть тут: [rsync (1) - Opennet](https://www.opennet.ru/cgi-bin/opennet/man.cgi?topic=rsync&category=1#lbAN)

## LOCAL => REMOTE

Запускаем на локальной машине:

    rsync -ahz /var/www/citilink.ru root@127.0.0.1:2022/var/www/citilink.ru

    rsync -ahz --stats --delete --exclude='logs' --exclude='bower_components' --exclude='node_modules' --exclude='tests' --exclude='htdocs/log' -e 'ssh -p 2022' /var/www root@10.1.20.90:/var/www

Простейший скрипт:

    RSYNC=/usr/bin/rsync
    SSH=/usr/bin/ssh
    KEY=/home/thisuser/cron/thishost-rsync-key
    RUSER=remoteuser
    RHOST=remotehost
    RPATH=/remote/dir
    LPATH=/this/dir/

    $RSYNC -az -e "$SSH -i $KEY" $RUSER@$RHOST:$RPATH $LPATH

## REMOTE => LOCAL

Запускаем на локальной машине:

## Ссылки

- http://linux-notes.org/rezervnoe-kopirovanie-s-rsync-v-linux/
- https://www.opennet.ru/cgi-bin/opennet/man.cgi?topic=rsync
- https://help.ubuntu.com/community/rsync
