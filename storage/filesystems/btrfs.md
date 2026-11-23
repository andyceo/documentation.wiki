Файловая система BTRFS
======================

## Устройство BTRFS и некоторая терминология

    sda1     sda2     sd..    sdn      <-- block devices (aka "Devices" in BTRFS terms)
     |        |        |       |
     +--logical address space--+
     |        |        |       |
     +--metadata and extents---+
     |        |        |       |
    @root   @usr     @home    @var     <-- subvolumes (root elements of filesystem, entry points)
     |        |        |       |
     +----files and folders----+


### Устройства

Это блочные устройства, на которых живет BTRFS. Она одновременно может жить сразу на нескольких.

- показать все файловые системы BTRFS и устройства: 

      sudo btrfs filesystem show

- показать все устройства на файловой системе BTRFS, примонтированной в `/`:

      sudo btrfs device stats /

- добавить устройство `/dev/sda2` к файловой системе BTRFS, примонтированной в `/`:

      sudo btrfs device add /dev/sda2 /

- после добавления нового устройства, можно конвертировать метаданные в формат RAID1 (был DUP), разместив вторую копию метаданных на новом устройстве:

      sudo btrfs balance start -mconvert=raid1,soft --background /

  -m: Tells Btrfs to only balance metadata block groups.
  convert=raid1: Converts metadata to RAID1, creating a mirrored copy on the new drive.
  ,soft: Highly recommended. This skips chunks that are already in the target profile (RAID1), which makes the process much faster and prevents unnecessary re-writing. 

- чтобы также конвертировать данные в RAID1 (а не только метаданные), выполнить:

      sudo btrfs balance start -dconvert=raid1,soft --background /

      sudo btrfs balance start -dconvert=raid1,soft,limit=5 --background /

- чтобы удалить BTRFS с устройства: 

      sudo btrfs device remove /dev/sda2 --background /

- если перед этим был RAID1 для метаданных или данных, сначала надо сконвертировать их обратно в DUP:

      sudo btrfs balance start -mconvert=dup --background /

- данные тоже сконвертировать обратно в single:

      sudo btrfs balance start -dconvert=single --background /


### Субвольюмы

В BTRFS нет томов, аналогичных томам в LVM. Есть `subvolume`. Это не блочное устройство и не может трактоваться так. Субвольюм гораздо ближе к понятию директория, чем к LVM-тому.

Имя субвольюма может быть произвольным и не обязано начинаться на `@`. Это просто соглашение, чтобы отличать папки от субвольюмов. Субвольюм с именен `@` и `subvolume id = 0` является истинным корневым субвольюмом, не показывается при использовании команды `btrfs subvolume list`. Субвольюмы должны начинаться с `@`, чтобы использовать `timeshift`.

- показать список всех субвольюмов: `btrfs subvolume list /path/to/any/subvolume`. Ключ `-d` покажет также субвольюмы, которые были удалены пользователем и на текущий момент находятся в процессе удаления с диска.
- создать субвольюм: `btrfs subvolume create /mnt/subvolume_name`. По умолчанию, владелец субвольюма будет `root`. Можно сменить владельца, используя `chown`
- удалить субвольюм: `btrfs subvolume delete /mnt/subvolume_name`. Также субвольюм можно удалить командой `rm`.
  - удалить все subvolumes в папке `/var/lib/docker/btrfs` (не повторять на рабочей системе!):

        sudo btrfs subvolume list /var/lib/docker/btrfs/subvolumes
        sudo ls /var/lib/docker/btrfs/subvolumes | xargs -i sudo btrfs subvolume delete /var/lib/docker/btrfs/subvolumes/'{}'

- посмотреть свойства субвольюма: `btrfs subvolume show /mnt/subvolume_name`
- вывести субвольюм, который будет монтироваться по умолчанию, если в параметрах монтирования не указан субвольюм:

        btrfs subvolume get-default /path/to/any/subvolume

- установить субвольюм, монтируемый по умолчанию: `btrfs subvolume set-default 258 /path/to/any/subvolume`

Субвольюм можно скопировать командой `cp`, но в результате получится просто новая директория. Более эффективный способ копирования (или бекапа субвольюмов) - это снапшоты. **Снапшот** - это такой же субвольюм, у которого установлены поля `Parent UUID` и `Received UUID` - записи о том, от какого субвольюма был произведен снапшот. У обычного субвольюма эти поля тоже есть, только пустые.

- создать снапшот: `btrfs subvolume snapshot /path/to/subvol /path/to/snapshot`
- создать снапшот "только для чтения": `btrfs subvolume snapshot -r /path/to/subvol /path/to/snapshot`. В этом случае снапшот нельзя будет изменять, файлы гарантировано останутся в том состоянии, в котором они пребывали на момент создания снапшота. Операция создания снапшота нерекурсивна: вместо вложенных сабвольюмов в снапшоте будут созданы пустые директории.
- установить/сбросить флаг "только для чтения" (работает для любых сабвольюмов, не только для снапшотов):

        btrfs property get /path/to/subvol ro
        btrfs property set /path/to/subvol ro true

- сравнить два субвольюма (они должны быть "только для чтения"):

        btrfs send --no-data -p SHAPSHOT_OLD  SHAPSHOT_NEW  |  btrfs receive --dump  |  grep ^update_extent

  Также, интересное решение находится здесь: https://github.com/sysnux/btrfs-snapshots-diff


## Создание файловой системы BTRFS на каком-либо блочном устройстве

    mkfs.btrfs /dev/sdc -L single_drive

`-L` задает метку файловой системе (необязательно)


## Полезные команды

- изменение размера файловой системы BTRFS

      sudo btrfs filesystem resize max /

- посмотреть метаинформацию о файловой системе (почти такую же, какая показывается после создания):

      sudo btrfs inspect-internal dump-super /dev/thedevicename


## Дедупликация

Сама по себе файловая система BTRFS предоставляет возможность дедупликации данных, но делается это сторонними утилитами.

- [bees](bees): утилита для поблочной дедупликации
- to be continued

@todo текст про дедупликацию ниже - перепроверить, т.к. он был написан давно.

Для того чтобы воспользоваться функцией дедупликации на BTRFS, нужно воспользоваться утилитой `bedup`, которая, в свою очередь, находится в пакете `burp`. Поэтому сначала установим `burp`:

    sudo aptitude install burp

Теперь можно запустить `bedup`:

    sudo bedup -n /var

, где флаг `-n` отключает чтение файла конфигурации `/etc/burp/burp.conf`, который мы после установки `burp` не настраивали, и задает примонтированную файловую систему для дедупликации, в данном случае, `/var`. Указывать надо именно точку монтирования, а не устройство.

Полезные ссылки:

- [btrfs | Русскоязычная документация по Ubuntu](http://help.ubuntu.ru/wiki/btrfs)
- [How do I recover a BTRFS partition that will not mount?](https://askubuntu.com/questions/157917/how-do-i-recover-a-btrfs-partition-that-will-not-mount)


## Управление сжатием

Просмотреть текущий статус сжатия папки:

    sudo btrfs property get /path/to/directory compression

Отключить сжатие для данной папки, действует только на новые файлы/папки внутри переданной директории:

    sudo btrfs property set /path/to/directory compression none


## Проверка файловой системы и ее починка

### btrfs scrub (можно выполнять на примонтированной файловой системе)

Команда `btrfs scrub` проверяет контрольные суммы данных и метаданных, а также пытается восстановить поврежденные данные из резервных копий (если файловая система настроена с соответствующими профилями RAID для данных/метаданных) при работе с монтированной и активной файловой системой.

Как запустить `scrub`:

- определить точку монтирования: `mount | grep btrfs`
- запустите `scrub`: `sudo btrfs scrub start /path/to/mountpoint`
- проверьте статус `scrub`: `sudo btrfs scrub status /path/to/mountpoint`


### btrfs check (файловая система должна быть отмонтирована)

Утилита `btrfs check` предназначена для проверки структурной целостности и является в основном оффлайн инструментом.

ПРЕДУПРЕЖДЕНИЕ: Опция `--repair` считается опасной и должна использоваться только как крайняя мера, желательно после консультации с экспертами и всегда после создания полной резервной копии, так как она может привести к необратимой потере данных.


### Резюме лучших практик

- Для обычного обслуживания монтированной файловой системы: Используйте btrfs scrub.
- Для глубокой проверки структурной целостности (оффлайн): Используйте btrfs check на не смонтированном устройстве.
- Избегайте использования fsck для Btrfs: Стандартная утилита fsck для btrfs — это заглушка, которая ничего не делает и всегда возвращает успешный результат. Для работы с Btrfs необходимо использовать специализированные команды из набора инструментов btrfs.


## Ошибки и решения

Если работая, вы получаете сообщения о том, что места на диске не хватает, но при этом команда `btrfs ` показывает, что место есть - то может быть, место кончилось для метаданных и новое место для метаданных не может быть выделено. Тогда надо освободить немного места (удалив некоторые ненужные файлы/программы) и сделать rebalance для файловой системы.

Часто встречается ошибка `BTRFS: could not find root 8` (Ubuntu 16.04). Можно попробовать такое решение:

    btrfs quota enable /
    reboot

[Источник](https://www.linux.org.ru/forum/general/12450391). Также можно попереходить по ссылкам на этой странице.


## Полезные утилиты

- `compsize`: пример использования: `sudo compsize -x /` - показывает истинный размер, занятый данными, с учетом сжатия и дедупликации. См. [справку](https://man.archlinux.org/man/extra/compsize/compsize.8.en).
- `btdu`: как `ncdu`, только для BTRFS. (В Arch Linux только в AUR)


## Периодическое обслуживание

В Debian/Ubuntu есть пакет `btrfsmaintenance`, который представляет из себя набор скриптов, написанных одним из авторов Btrfs, которые могут осуществлять периодические проверки файловой системы и ее обслуживание. Всего есть 4 вида периодических работ: `defrag`, `balance`, `scrub`, `trim`.

ВАЖНО! Просто поставить пакет мало, нужно настроить расписание и включить сервисы `systemd` самостоятельно. Вот краткая инструкция, как это сделать:

- установить пакет:

      sudo apt install btrfsmaintenance

- настроить расписание так, как нужно в файле `/etc/default/btrfsmaintenance`. Рекомендуется:

      BTRFS_DEFRAG_PERIOD="none"
      BTRFS_BALANCE_PERIOD="none"
      BTRFS_SCRUB_PERIOD="weekly"
      BTRFS_TRIM_PERIOD="weekly"

  то есть дефрагментация и ребалансинг - отключены, `scrub` и `trim` выполняются раз в неделю. `trim` нужен только для ssd-дисков

- запустить (разово) сервис, который читает конфиг и проставляет нужные скрипты в расписание, с указанной периодичностью:

      sudo systemctl restart btrfsmaintenance-refresh

- включить сервис-наблюдатель, который будет следить за конфигом и обновлять расписание проверок, если оно изменится:

      sudo systemctl enable --now btrfsmaintenance-refresh.path

- можно включить таймеры вручную:

      sudo systemctl enable --now btrfs-scrub.timer

- проверить, что необходимые таймеры запустились:

      sudo systemctl list-timers "btrfs*"


## Инструкция: Перенос данных Flatpak на отдельный Btrfs-сабвольюм

1. Подготовка и остановка процессов. Перед началом работы необходимо завершить все запущенные приложения Flatpak, чтобы избежать ошибок блокировки файлов и повреждения данных:

       flatpak kill $(flatpak ps --columns=application)

2. Создание нового сабвольюма:

       # Монтируем корень файловой системы Btrfs (замените `/dev/sda2` на ваш системный раздел)
       sudo mount -o subvolid=5 /dev/sda2 /mnt

       # Создаем новый сабвольюм специально для Flatpak:
       sudo btrfs subvolume create /mnt/@flatpak

**Шаг 3. Копирование данных**
Переносим все данные. Флаг `--reflink=always` гарантирует, что Btrfs использует механизм Copy-on-Write (CoW), то есть файлы скопируются мгновенно и не займут дополнительного места на диске:

```bash
sudo cp -a --reflink=always /mnt/@rootfs/var/lib/flatpak/. /mnt/@flatpak/

```

**Шаг 4. Проверка целостности (верификация)**
Убеждаемся, что всё скопировалось корректно. Если директории идентичны, эти команды отработают молча (выберите одну из двух):

```bash
# Вариант с rsync (рекомендуемый, быстрее работает с симлинками):
sudo rsync -anvi /mnt/@rootfs/var/lib/flatpak/ /mnt/@flatpak/

# Вариант с diff (альтернатива):
sudo diff -rq --no-dereference /mnt/@rootfs/var/lib/flatpak/ /mnt/@flatpak/

```

**Шаг 5. Подключение нового сабвольюма**
Убираем старую папку (сохраняя её как бэкап на всякий случай) и создаем пустую точку монтирования:

```bash
sudo mv /var/lib/flatpak /var/lib/flatpak.bak
sudo mkdir /var/lib/flatpak

```

Монтируем новый сабвольюм в систему (снова замените `/dev/sda2` на ваш раздел):

```bash
sudo mount -o subvol=@flatpak /dev/sda2 /var/lib/flatpak

```

**Шаг 6. Настройка автомонтирования при загрузке (fstab)**
Чтобы сабвольюм подключался автоматически после перезагрузки ПК, его нужно добавить в `/etc/fstab`.

Сначала узнайте UUID вашего раздела (если не помните):

```bash
blkid /dev/sda2

```

Затем откройте `/etc/fstab` и добавьте туда следующую строку, заменив `ВАШ-UUID` на актуальный, а также проверив опции монтирования (например, `compress=zstd`, если используете):

```text
UUID=ВАШ-UUID   /var/lib/flatpak   btrfs   subvol=@flatpak,defaults   0   0

```

> **Совет:** После перезагрузки компьютера и проверки работоспособности всех Flatpak-приложений, не забудьте удалить бэкап `sudo rm -rf /var/lib/flatpak.bak`, чтобы освободить место.


## Ссылки

- [Official docpage](https://btrfs.readthedocs.io/en/latest/Introduction.html)
- [Sysadmin Guide (OBSOLETE)](https://archive.kernel.org/oldwiki/btrfs.wiki.kernel.org/index.php/SysadminGuide.html)
- http://www.bog.pp.ru/work/btrfs.html
- [BTRFS для самых маленьких](https://habr.com/ru/companies/veeam/articles/458250/)
- [Btrfs Snapshot Disk Usage Analyzer (btsdu)](https://github.com/rkapl/btsdu)
- https://fedoramagazine.org/working-with-btrfs-snapshots/
- https://linuxreviews.org/Btrfs
- https://linuxhint.com/use-btrfs-snapshots/
