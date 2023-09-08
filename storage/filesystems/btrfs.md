Файловая система BTRFS
======================

## Дедупликация

Сама по себе файловая система BTRFS предоставляет возможность дедупликации данных, но делается это сторонними утилитами.

- [bees](https://github.com/Zygo/bees): утилита для поблочной дедупликации. Установить в Arch Linux: `sudo pacman -S bees`. См. также [Forza:Btrfs/Deduplication/Bees](https://wiki.tnonline.net/w/Btrfs/Deduplication/Bees)
- to be continued

@todo текст про дедупликацию ниже - перепроверить, т.к. он был написан давно.

Для того, чтобы воспользоваться функцией дедупликации на BTRFS, нужно воспользоваться утилитой `bedup`, которая, в свою очередь, находится в пакете `burp`. Поэтому сначала установим `burp`:

    sudo aptitude install burp
    
Теперь можно запустить `bedup`:

    sudo bedup -n /var
    
где флаг `-n` отключает чтение файла конфигурации `/etc/burp/burp.conf`, который мы после установки `burp` не настраивали, и задает примонтированную файловую систему для дедупликации, в данном случае, `/var`. Указывать надо именно точку монтирования, а не устройство.

Полезные ссылки:

- [btrfs | Русскоязычная документация по Ubuntu](http://help.ubuntu.ru/wiki/btrfs)
- [How do I recover a BTRFS partition that will not mount?](https://askubuntu.com/questions/157917/how-do-i-recover-a-btrfs-partition-that-will-not-mount)


## Работа с subvolumes (на примере папки с Docker)

Удалить все subvolumes в папке `/var/lib/docker/btrfs` (не повторять на рабочей системе!):

    sudo btrfs subvolume list /var/lib/docker/btrfs/subvolumes
    sudo ls /var/lib/docker/btrfs/subvolumes | xargs -i sudo btrfs subvolume delete /var/lib/docker/btrfs/subvolumes/'{}'


## Ошибки и решения

Часто встречается ошибка `BTRFS: could not find root 8` (Ubuntu 16.04). Можно попробовать такое решение:

    btrfs quota enable /
    reboot

[Источник](https://www.linux.org.ru/forum/general/12450391). Также можно попереходить по ссылкам на этой странице.


## Полезные утилиты

- `compsize`: пример использования: `sudo compsize -x /` - показывает истинный размер, занятый данными, с учетом сжатия и дедупликации. См. [справку](https://man.archlinux.org/man/extra/compsize/compsize.8.en).
- `btdu`: как `ncdu`, только для BTRFS. (В Arch Linux только в AUR)


## Ссылки

- http://www.bog.pp.ru/work/btrfs.html
- [BTRFS для самых маленьких](https://habr.com/ru/companies/veeam/articles/458250/)
