find
====

Страница документации и полезных сниппетов для утилиты `find`.


## Примеры использования find

- найти все файлы вида `RLE-*.json`:

      find . -name 'RLE-*.json' -type f

- переименовать все найденные файлы вида `RLE-*.json` в `RLTE-*.json`:

      find . -name 'RLE-*.json' -type f -exec sh -c 'mv "{}" `echo "{}" | sed "s/RLE-/RLTE-/g"`' \;

- глобальный поиск и замена в файлах в текущей директории:

      find -type f -exec sed -i -e 's/search/replace/g' {} \;

- найти битые симлинки ([источник](https://unix.stackexchange.com/questions/34248/how-can-i-find-broken-symlinks)):

      find . -xtype l  # GNU implementation of find
      find . -type l ! -exec test -e {} \; -print  # portable solution
