## Настройка

Заменить в файле конфигурации ansible:

hash_behaviour = merge

## Разработка своих модулей

Подробно описана в многочисленных туториалах. Важно! Чтобы файлик модуля был без расширения `.py`, т.е. имя файла должно в точности соответствовать имени модуля, иначе Ansible не поймет.

Ссылки:

- [Developing Modules](http://docs.ansible.com/ansible/developing_modules.html)
- [dmidecode - пример простейшего модуля](https://github.com/rishabhdas/dmidecode-ansible/blob/master/library/dmidecode.py)
