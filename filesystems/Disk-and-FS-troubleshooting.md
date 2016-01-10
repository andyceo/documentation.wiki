На этой странице мы рассматриваем различные проблемы, которые могут возникнуть с дисками и/или файловыми системами, и методы их починки.

## Починка

В случае, если вы точно знаете, что у вас какие-то проблемы с конкретной файловой системой `ext4`, неважно, с ней ли самой, или из-за дисковых ошибок, то можно починить ее следующими действиями:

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
    
    sudo e2fsck -cty /dev/sda
    
также можно указывать устройство lvm (логический диск):
    
    sudo e2fsck -cty /dev/mapper/your-logical-volume
    
Эта команда просканирует диск с помощью утилиты badblocks, и затем попытается исправить ошибку.

Также можно запустить более жесткое сканирование на плохие блоки (запись случайных паттернов в блок) с помощью команды 

    sudo e2fsck -cc -ty /dev/sda
    
Опции `-cc` и `-c` определяют режим сканирования на плохие сектора.

## Диагностика

О проблемах с диском или файловой системой можно узнать несколькими способами. Рассмотрим два из них:

1. S.M.A.R.T.
2. dmesg.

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

Эти записи попадают в журнал, когда невозможно прочитать сектор, в данном случае - сектор 962149976. Также как и в случае со S.M.A.R.T., нужно выяснить, на какой раздел и какую файловую систему приходится данный сектор, и запустить на нем команды из пункта **Починка**.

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
    
## Ссылки

- [Smartmontools Ubuntu Wiki [en]](https://help.ubuntu.com/community/Smartmontools)
- [FilesystemTroubleshooting](https://help.ubuntu.com/community/FilesystemTroubleshooting)
- [Бэдблоки, (почти)умерший хард и как мне удалось разобраться со всем этим делом](http://kubuntu.ru/node/7514)
- [Восстановление сбойных секторов на диске в Ubuntu](http://saradmin.ru/?p=583)
- [Что делать если в dmesg - reallocate failed? НЕ ПОВТОРЯТЬ ОПАСНО ДЛЯ ЖИЗНИ!](http://www.stableit.ru/2010/05/dmesg-reallocate-failed.html)
