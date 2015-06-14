**Протестировано под Ubuntu 14.04.**

Официальная страница SQLite: https://www.sqlite.org/

Установка SQLite:

    sudo aptitude install sqlite
    
После этого можно открыть имеющуюся базу данных SQLite:

    sqlite3 dbase.db
    
Можно установить GUI-утилиту для просмотра SQLite-баз:

    sudo aptitude install sqlitebrowser
    
Скрипт, с помощью которого можно получить csv-файл с экспортированными данными из SQLite-базы:

    #!/bin/bash

    sqlite3 dbase.db <<!
    .headers on
    .mode csv
    .output out.csv
    select * from TABLE_NAME limit 10;
    !

Если кодировка, в которой хранились данные, отлична от UTF-8 (например, DOS-кодировка 866), то можно перекодировать полученный csv-файл с помощью команды:

    cat out.csv | iconv -fcp866
    
