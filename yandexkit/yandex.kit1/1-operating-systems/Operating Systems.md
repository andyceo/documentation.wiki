[PDF](http://narod.yandex.ru/disk/12050075001/20110314-01-yaCIT-lecture-os-intro.pdf)

## План лекции

- Unix и *nix

    Unix - 1969 г.

- системные вызовы

    Стандартизован их формат - POSIX. POSIX-программу можно запустить под Windows, доставив библиотек.

    Стандартизованы библиотеки - ISO C/C++

- `strace` и `ltrace`

- Планировщики ЦПУ и ввода-вывода

- Управление памятью

## Конспект

ОС - предоставляет среду для приложений, через набор библиотек и системные вызовы. Посмотреть в Linux как это происходит можно через `strace` (трассировка системных вызовов) и `ltrace` (трассировка библиотек).

Первый код - на 24:30 (ассемблер с системным вызовом write).

См. файл `hello.s`

Чтобы скомпилировать, нужно сначала построить объектный файл сначала:

    nasm -f elf hello.s

Если команды `nasm` нет, то ее надо поставить:

    sudo aptitude install nasm

Затем слинковать:

    ld -s -o hello hello.o

Однако, линковщик `ld` дает следующие ошибки:

    ld: i386 architecture of input file `hello.o' is incompatible with i386:x86-64 output
    ld: warning: cannot find entry symbol _start; defaulting to 00000000004000b0

Первая из них:

    ld: i386 architecture of input file `hello.o' is incompatible with i386:x86-64 output

Заключается в том, что ликовщик ждет 64-разрядный файл для архитектуры x86-64, а вызов команды

    nasm -f elf hello.s

производит объектный файл для 32-разрядной архитектуры. Команда

    nasm -hf

покажет доступные форматы вывода утилиты `nasm`:

    valid output formats for -f are (`*' denotes default):
  * bin       flat-form binary files (e.g. DOS .COM, .SYS)
    ith       Intel hex
    srec      Motorola S-records
    aout      Linux a.out object files
    aoutb     NetBSD/FreeBSD a.out object files
    coff      COFF (i386) object files (e.g. DJGPP for DOS)
    elf32     ELF32 (i386) object files (e.g. Linux)
    elf64     ELF64 (x86_64) object files (e.g. Linux)
    elfx32    ELFX32 (x86_64) object files (e.g. Linux)
    as86      Linux as86 (bin86 version 0.3) object files
    obj       MS-DOS 16-bit/32-bit OMF object files
    win32     Microsoft Win32 (i386) object files
    win64     Microsoft Win64 (x86-64) object files
    rdf       Relocatable Dynamic Object File Format v2.0
    ieee      IEEE-695 (LADsoft variant) object file format
    macho32   NeXTstep/OpenStep/Rhapsody/Darwin/MacOS X (i386) object files
    macho64   NeXTstep/OpenStep/Rhapsody/Darwin/MacOS X (x86_64) object files
    dbg       Trace of all info passed to output stage
    elf       ELF (short name for ELF32)
    macho     MACHO (short name for MACHO32)
    win       WIN (short name for WIN32)

Для 64-разрядной архитектуры, надо выбирать `-f elf64`:

    nasm -f elf64 hello.s

Снова запустим линковшик:

    ld -s -o hello hello.o

На выходе получим исполняемый файл `hello`, и предупреждение:

    ld: warning: cannot find entry symbol _start; defaulting to 00000000004000b0

которое происходит из-за того, что линкер ищет точку входа со стандартным именем `_start`, которой в нашем файле нет. (К слову, файл `hello` на данный момент можно запустить и он корректно отработает.) Поэтому, чтобы это предупреждение не появлялось, нужно либо в файле `hello.s` переименовать `global start` в `global _start`, либо запустить линковщик с явным указанием точки входа:

    ld -e start -s -o hello hello.o

Запустить:

    ./hello

Программа напечатает

    Hello world!

Всю эту свистопляску с архитектурой x86-64 можно было бы решить и по-другому, запустив `nasm` как и прежде с опцией `-f elf` (которая на самом деле синоним `elf32`), но указав ликовщику, чтобы он сгенерировал 32-разрядный исполняемый файл:

    nasm -f elf hello.s
    ld -m elf_i386 -e start -s -o hello hello.o

Это правильнее, потому что файл `hello.s` содержит код на 32-разрядном ассемблере (i386), а не на x86-64.

Запустить получившуюся программу в отладчике:

    gdb ./hello

В консоли отладчмка написать

    break _start

Но у этой программы не загружена таблица символов, и нет main, поэтому отладчику непонятно, на чем остановиться.

Посмотреть дамп объектного файла:

    objdump -d hello

то что выведется - это та последовательность байт, которая исполняется.

Что плохо в этом примере? На самом деле, пишут как файле `hello.c`, а там синтаксис ассемблера AT&T (в файле `hello.s` - Intel).

Отступление про init scripts. id:5:initdefant, про то, что иногда надо читать исходники ядра.

Pentium: int 80 - медленно. sysenter/sysexit. Вызов этих команд требует специального обрамления.

На самом деле, пишут как в файле `hello2.c`.

В стандарте POSIX написано, что нужно подключить заголовочный файл `unistd.h`, тогда будет определена функия `write`, `write` - название системного вызова, функция, которая есть в библиотеке языка C. Ну и системный вызов происходит в библиотеке языка C.

Как понять, что происходит при работе программы?

- `strace`
- `ltrace`

Написали `hello.s`, но под отладчиком не смогли выполнить, поскольку не помнили, где у нас входная точка и где поставить точку прерывания.

Как еще можно посмотреть? `strace`.

    strace ./hello

`strace` показывает каждый системный вызов, который делает программа.

Мы видим, что наш `hello` вышел с кодом 1, т.к. мы не заботились о коде выхода.

А вызов `write`, который мы запрограммировали на ассемблере, `strace` представила как вызов библиотечной функции. Если бы надо было определить аргументы `write`, можно было бы использовать `strace`, но можно воспользоваться:

    man 2 write

2 - это раздел man - руководство программиста Linux.

    man strace

Можно, не имея исходников программы, посмотреть, что программа делает, и если она работает некорректно, то можно посмотреть в каком месте: не хватило прав доступа, нужного файла не оказалось на месте, или вы хотели бы знать, но не знаете, как называется ее конфигурационный файл. `strace` можно указать ключ `-e` - выражение для фильтрации тех вызовов, которые надо показать.

    strace sh -c 'echo Hello world'

Но это тоже не все вызовы. `strace` не отследила процесс-потомок. Чтобы показала все, надо добавить ключ `-f` - follow forks.

    strace -f sh -c 'echo Hello world'

Вызовов много, отфильтруем вызовы `write`:

    strace -f -e write sh -c 'echo Hello world'

Для сисадмино обычно интересен вызов `open` - когда программа пытается что-то открыть.

    strace -f -e open sh -c 'echo Hello world'

И оказывается, когда выполнялась эта программа, открывалось как минимум два файла:

    open("/etc/ld.so.cache", O_RDONLY|O_CLOEXEC) = 3
    # это кеш динамически подгружаемых библиотек

    open("/lib/x86_64-linux-gnu/libc.so.6", O_RDONLY|O_CLOEXEC) = 3
    # файл с библиотекой языка C

Все это динамически подгружалось этому процессу в память.

Стандартный выход (файл терминала) не открывался потому, что он уже открыт, и унаследовался от родительского процесса. Открытые файлы по умолчанию наследуются.

`ltrace` - какие библиотечные вызовы делала программа.

    ltrace sh -c 'echo Hello world'

Тут мы тоже видим write, но это не системный вызов, а функция-обертка библиотеки языка C. Мы видим функции копирования памяти `mempcpy`, функцию освобождения памяти `free`, функцию выделения памяти `malloc`. Фукция сравнения строк - `strcmp` - здесь мы видим, как оболочка пыталась определить, что мы с ее помощью хотим запустить:

    strcmp("echo", "jobs")                                               = -5
    strcmp("echo", "continue")                                           = 2
    strcmp("echo", "export")                                             = -21
    strcmp("echo", "exec")                                               = -21
    strcmp("echo", "eval")                                               = -19
    strcmp("echo", "echo")                                               = 0

Shell: /bin/*sh

Интерпретатор команд *nix

Вот как он выглядит в псевдокоде:

while (1) {
    write(1, "$ ", 2);
    readcmd(cmd, args); // parse user input
    if ((pid == fork() == 0) {  // child?
        exec (cmd, args, 0);
    } else if (pid > 0) { // parent?
        wait(0); // wait for child to terminate
    } else {
        perror("fork");
    }
}

write(1, "$ ", 2) - печатает приглашение на экран
1 - это стандартный вывод
"$ " - приглашение
2 - длина приглашения

readcmd(cmd, args) - внутренняя команда, читает аргументы,

