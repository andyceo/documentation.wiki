find
====

Страница документации и полезных сниппетов для утилиты `find`.


## Примеры использования find

- найти все файлы вида `RLE-*.json`:

      find . -name 'RLE-*.json' -type f

- переименовать все найденные файлы вида `RLE-*.json` в `RLTE-*.json`:

      find . -name 'RLE-*.json' -type f -exec sh -c 'mv "{}" `echo "{}" | sed "s/RLE-/RLTE-/g"`' \;
