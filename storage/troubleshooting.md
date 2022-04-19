На этой странице мы рассматриваем различные проблемы, которые могут возникнуть с дисками и/или файловыми системами, и методы их починки.


## Починка файловой системы ext4

В случае, если вы точно знаете, что у вас какие-то проблемы с конкретной файловой системой `ext4`, неважно, с ней ли самой, или из-за дисковых ошибок, то можно починить ее следующими действиями. Имейте в виду, что плохие секторы в этом варианте, будут помечены на уровне файловой системы, а не самого диска (SMART reallocation).

Узнаем, замонтирована файловая система или нет, и если да, то куда:

    mount

получим примерно такой вывод:

    .....
    .....
    /dev/sda1 on /media/your/mounted/path type ext4 (rw,nosuid,nodev,uhelper=udisks2)
    .....
    .....

поэтому, чтобы продолжить, систему надо сначала отмонтировать:

    sudo umount /media/your/mounted/path

После этого, можно начать восстановление файловой системы с помощью утилиты `e2fsck`:

    sudo e2fsck -cty /dev/sda1

Обратите внимание, что нужно указывать именно раздел (`/dev/sda1`), а не устройство (`/dev/sda`). Указание устройства вмето раздела приведет к подобной ошибке:

    e2fsck 1.42.9 (4-Feb-2014)
    ext2fs_open2: Bad magic number in super-block
    e2fsck: Superblock invalid, trying backup blocks...
    e2fsck: Bad magic number in super-block при попытке открыть /dev/sdc
    
    The superблок could not be read or does not describe a valid ext2/ext3/ext4
    ФС.  If the устройство is valid and it really contains an ext2/ext3/ext4
    ФС (and not swap or ufs or something else), then the superблок
    is corrupt, and you might try running e2fsck with an alternate superблок:
      e2fsck -b 8193 <устройство>
    or
      e2fsck -b 32768 <устройство>

также можно указывать устройство lvm (логический диск):

    sudo e2fsck -cty /dev/mapper/your-logical-volume

Эта команда просканирует диск с помощью утилиты `badblocks`, и затем попытается исправить ошибку. Утилита `badblocks` просто помечает в существующей файловой системе не заремапленные винчестером bad блоки (либо у винчестера уже закончились резервные сектора, что очень плохо для его дальнейшей жизни, либо система успела наткнутся на bad блок, который винчестер ещё не успел спрятать, что значит что скорее всего такой сектор после ремапа будет нормально читаться и писаться). На не отформатированных разделах не работает. Если раздел переформатировать - то нужно будет заново запускать эту утилиту. Или форматировать сразу с опцией отключающей быстрое форматирование, в этом случае форматирование будет происходить с верификацией и все бэдблоки будут занесены в карту диска, до следующего форматирования. Такая система отметки bad блоков в файловых системах существует со времен появления первых дискет и винчестеров (в те времена винчестеры не умели прятать bad блоки автоматом, да и вообще не умели их прятать).

Также можно запустить более жесткое сканирование на плохие блоки (запись случайных паттернов в блок) с помощью команды:

    sudo e2fsck -cc -ty /dev/sda

Опции `-cc` и `-c` определяют режим сканирования на плохие сектора.

Также, можно рассмотреть флаги `-cfpv` команды `e2fsck`:

    sudo e2fsck -cfpv /dev/sda

Параметр `c` ищет плохие блоки и добавляет их в список, `f` принуждает сделать проверку ФС, `p` чинит все что может быть безопасно починено, и `v` это подробный режим, чтобы вы видели прогресс.

Вышеуказанная команда пройдется по диску, починит его и пометит плохие сектора для ФС, чтобы в будущем она не писала туда данные.

Вывод команды будет примерно следующим:

    ubuntu@ubuntu:~$ sudo e2fsck -cfpv /dev/sda1
    /dev/sda1: Updating bad block inode.
    
    191888 inodes used (0.32%, out of 60792832)
     60 non-contiguous files (0.0%)
     194 non-contiguous directories (0.1%)
     # of inodes with ind/dind/tind blocks: 0/0/0
     Extent depth histogram: 144736/6
     4952754 blocks used (2.04%, out of 243168768)
     11 bad blocks
     1 large file
    
    110870 regular files
     16787 directories
     55 character device files
     25 block device files
     0 fifos
     2 links
     64140 symbolic links (47056 fast symbolic links)
     2 sockets
    ------------
     191881 files
    ubuntu@ubuntu:~$


## Починка на уровне самого диска (S.M.A.R.T.)

На современных винчестерах бед блоки ремапятся на аппаратном уровне автоматически, делается это в несколько шагов. С начала сектора на подозрении попадают в очередь `Reallocated_Event_Count`, в смарте винта можно посмотреть сколько таких секторов на текущий момент:

    196 Reallocated_Event_Count 0x0032 200 200 000 Old_age Always - 0

если после нескольких проходов диагноз подтверждается, то контроллер винчестера их перемещает в очередь `Current_Pending_Sector`, параметр в смарте отражает количество таких секторов в очереди:

    197 Current_Pending_Sector 0x0032 200 200 000 Old_age Always - 0

и только после этого такие сектора ремапятся и попадают в таблицу переназначенных секторов, количество таких секторов мы видим в параметре смарта:

    5 Reallocated_Sector_Ct 0x0033 200 200 140 Pre-fail Always - 0

Это в упрощенном варианте. Так что если у Вас во всех трех пунктах значение столбца RAW не нулевые - значит ваш винчестер активно отбрасывает коньки.
 
Можно заставить винчестер заремапить тот или иной сектор вручную, с помощью утилиты `hdparm`. Эта утилита читает диск напрямую, в обход всех файловых систем и слоя блочного доступа в Linux. Нужно знать номер сектора, который вы хотите заремапить. См. раздел **Диагностика**, чтобы узнать номер сектора/секторов. Допустим, у нас есть номер плохого сектора и он равен `1261069669`.

Убедимся, что этот сектор действительно не может быть прочитан:

    sudo hdparm --read-sector 1261069669 /dev/sda

Вывод:

    /dev/sda: Input/Output error

Будьте внимательны, такой вывод может быть дан и в том случае, если вы указали номер сектора за пределами всего диска вообще. Также попробуйте почитать соседние сектора, `1261069668` и `1261069670`.
 
Теперь запишем в сектор нули. Это заставит диск перераспределить плохой сектор в другое место (sector reallocate). Имейте в виду, что прошлые данные в этом секторе будут потеряны навсегда!

    sudo hdparm --write-sector 1261069669 /dev/sda
    
Вывод:

    /dev/sda:
    Use of --write-sector is VERY DANGEROUS.
    You are trying to deliberately overwrite a low-level sector on the media
    This is a BAD idea, and can easily result in total data loss.
    Please supply the --yes-i-know-what-i-am-doing flag if you really want this.

    Program aborted.

Нужно предоставить флаг `--yes-i-know-what-i-am-doing`, чтобы команда была действительно выполнена:

    sudo hdparm --write-sector 1261069669 –yes-i-know-what-i-am-doing /dev/sda

Вывод:

    /dev/sda: re-writing sector 1261069669: succeeded

Теперь, можно использовать `hdparm` снова, чтобы проверить доступность перераспределенных секторов:

    sudo hdparm --read-sector 1261069669 /dev/sda

Вывод:

    /dev/sda:
    reading sector 1261069669: succeeded
    (... выведется много нулей...)

Проверим через S.M.A.R.T., что значения соответствующих счетчиков изменились:

    sudo smartctl -a -d ata /dev/sda | grep -i reallocated

Вывод:

    5 Reallocated_Sector_Ct   0x0033   100   100   005    Pre-fail  Always       –       2
    196 Reallocated_Event_Count 0x0032   100   100   000    Old_age   Always       –       2

Эту процедуру нужно повторить для всех сбойных секторов.

Этот алгоритм запрограммирован в скрипте [hdcure.sh](https://github.com/andyceo/bash_scripts/blob/master/hdcure.sh). Используйте его аккуратно и на свой страх и риск!


## Диагностика

О проблемах с диском или файловой системой можно узнать несколькими способами. Рассмотрим два из них:

1. S.M.A.R.T
2. dmesg
3. journalctl (для систем с systemd)


### S.M.A.R.T.

В первом случае, любой из смарт-тестов, закончившийся ошибкой, или не закончившийся из-за ошибки, говорит о проблеме с диском. Ясно, что из-за проблемы с диском может быть проблема с файловой системой, но она может никак себя не проявлять, если проблемное место пока не используется файловой системой. Запустите полный смарт-тест в фоновом режиме, чтобы проверить диск:

    sudo smartctl -t long /dev/sda

Можно периодически подсматривать за прогрессом (`-d ata` представляет SATA-диск):

    sudo smartctl -d ata -a /dev/sda

или

    sudo smartctl -c /dev/sda | grep remain -B 1

В случае ошибок, тест не будет завершен, а при просмотре логов смарта командой `sudo smartctl -d ata -a /dev/sda` можно будет заметить следующие строки:

    SMART Self-test log structure revision number 1
    Num  Test_Description    Status                  Remaining  LifeTime(hours)  LBA_of_first_error
    # 1  Extended offline    Completed: read failure       50%     10623         893916872
    # 2  Short offline       Completed: read failure       90%     10621         893916872
    # 3  Short offline       Completed: read failure       90%     10621         893916872
    # 4  Extended offline    Completed: read failure       50%     10620         893916872

После этого, надо выяснить, какому разделу (partition) принадлежит этот битый лог, какой файловой системе, и запустить команды из пункта **Починка**.


### dmesg

Во втором, по мере использования компьютера, и чтения данных с диска, можно заметить в журнале примерно следующее:

    [149070.165738] ata1.00: exception Emask 0x0 SAct 0x0 SErr 0x0 action 0x0
    [149070.165749] ata1.00: irq_stat 0x40000001
    [149070.165756] ata1.00: failed command: READ DMA EXT
    [149070.165768] ata1.00: cmd 25/00:08:58:3e:59/00:00:39:00:00/e0 tag 18 dma 4096 in
    [149070.165768]          res 51/40:08:58:3e:59/00:00:39:00:00/e0 Emask 0x9 (media error)
    [149070.165774] ata1.00: status: { DRDY ERR }
    [149070.165778] ata1.00: error: { UNC }
    [149070.510765] ata1.00: configured for UDMA/133
    [149070.510799] sd 0:0:0:0: [sda]  
    [149070.510804] Result: hostbyte=DID_OK driverbyte=DRIVER_SENSE
    [149070.510808] sd 0:0:0:0: [sda]  
    [149070.510812] Sense Key : Medium Error [current] [descriptor]
    [149070.510819] Descriptor sense data with sense descriptors (in hex):
    [149070.510822]         72 03 11 04 00 00 00 0c 00 0a 80 00 00 00 00 00 
    [149070.510838]         39 59 3e 58 
    [149070.510847] sd 0:0:0:0: [sda]  
    [149070.510851] Add. Sense: Unrecovered read error - auto reallocate failed
    [149070.510856] sd 0:0:0:0: [sda] CDB: 
    [149070.510859] Read(10): 28 00 39 59 3e 58 00 00 08 00
    [149070.510874] end_request: I/O error, dev sda, sector 962149976
    [149070.510906] ata1: EH complete

Эти записи попадают в журнал, когда невозможно прочитать сектор, в данном случае - сектор `962149976`. Также как и в случае со S.M.A.R.T., нужно выяснить, на какой раздел и какую файловую систему приходится данный сектор, и запустить на нем команды из пункта **Починка**.

Посмотреть все найденные плохие сектора за время текущей сессии можно следующей командой:

    dmesg | grep "dev sda, sector"

Получите примерно следующий вывод:

    [195026.031492] end_request: I/O error, dev sda, sector 962151624
    [195027.962659] end_request: I/O error, dev sda, sector 962151624
    [195152.097729] end_request: I/O error, dev sda, sector 962119200
    [209373.151869] end_request: I/O error, dev sda, sector 893916872
    [209375.274001] end_request: I/O error, dev sda, sector 893916872
    [209377.180616] end_request: I/O error, dev sda, sector 893918616
    [209379.111782] end_request: I/O error, dev sda, sector 893918616

Можно собрать все подобные сектора в один файл:

    dmesg | grep "dev sda, sector" | cut -d " " -f 8 | uniq | sort > badsectors.txt

### journalctl

Нижеследующая команда сканирует записи за все доступное в журнале время, выявляет сообщения об ошибках для диска `sda`, затем выводит номера секторов, сортирует их (это требуется для последующей работы команды `uniq`), и записывает в файл с указанием количества, сколько раз тот или иной сектор встречался в логах (иными словами, формирует файл, в котором сохранены номера проблемных секторов с указанием количества неудачных попыток чтения того или иного сектора).

Не забудьте поменять `sda` на нужный диск:

    sudo journalctl -p err | grep 'print_req_error.*dev sda, sector' | awk '{print $12}' | sort | uniq -c > sda_badblocks.txt

После выполнения в файле `sda_badblocks.txt` будут перечислены найденные проблемные сектора, над которыми нужно запустить команды из пункта **Починка**.


## Утилиты и различные кейсы

- удалить файл, который находится в слишком длинной папке и имеет неправильные атрибуты, тем не менее, `fsck` считает что с файловой системой все в порядке:
    
        sudo debugfs -w -R "rm some/long/directory/file" /dev/vg/lv

    Также можно использовать команду `ls` внутри кавычек

- Посмотреть информацию о файловой системе:
        
        sudo tune2fs -l /dev/vg/lv

    или

        sudo dumpe2fs -h /dev/vg-rapira-home/home
        # дополнительно показывает информацию о журнале

- права для папок внутри `/home` по умолчанию `750`

- проверить файловую систему и пометить плохие блоки (щадящий медленный режим, см. `man e2fsck` для справки по флагам)

        sudo e2fsck -fccky /dev/sdXX

- оптимизация и тонкая настройка `ext4`: https://wiki.archlinux.org/title/ext4


## Ссылки

- [Smartmontools Ubuntu Wiki [en]](https://help.ubuntu.com/community/Smartmontools)
- [FilesystemTroubleshooting](https://help.ubuntu.com/community/FilesystemTroubleshooting)
- [Бэдблоки, (почти)умерший хард и как мне удалось разобраться со всем этим делом](http://kubuntu.ru/node/7514)
- [Восстановление сбойных секторов на диске в Ubuntu](http://saradmin.ru/?p=583)
- [Что делать если в dmesg - reallocate failed? НЕ ПОВТОРЯТЬ ОПАСНО ДЛЯ ЖИЗНИ!](http://www.stableit.ru/2010/05/dmesg-reallocate-failed.html)
- [Подробное описание полей S.M.A.R.T.](http://www.ixbt.com/storage/hdd-smart-testing.shtml)
- [Forcing a hard disk to reallocate bad sectors](http://www.sj-vs.net/forcing-a-hard-disk-to-reallocate-bad-sectors/)
- [Гальванизация трупа: как удалось оживить битый HDD для хранения чего-нибудь ненужного](http://habrahabr.ru/post/252211/)
- [Исправление ошибок файловой системы Ubuntu «Файловая система доступна только для чтения»](http://nastroyvse.ru/opersys/lix/oshibka-dostupa-k-fajlam-v-ubutu.html)
- [The Analysis of Drive Issues](https://wiki.unraid.net/The_Analysis_of_Drive_Issues#Drive_Interface_Issues)
- [I used to write disk firmware for WD...](https://serverfault.com/questions/104417/how-do-i-easily-repair-a-single-unreadable-block-on-a-linux-disk/431051#431051) - комментарий про работу современных винчестеров от человека, который писал для них прошивки
- [Copying Files from Failing Drive](https://askubuntu.com/questions/1021969/copying-files-from-failing-drive) - в основном про `ddrescue`
