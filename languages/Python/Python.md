Язык программирования Python
============================

Здесь собраны интересные ссылки, сниппеты, документация о языке программирования `Python` и проектах на нем.


## Виртуальное окружение

1. Войти в папку проекта: `cd ~/my_python3_project`
2. Создать в папке проекта виртуальное окружение с именем `venv`: `python3 -m venv venv`
3. Активировать окружение `venv`: `source venv/bin/activate`

Приглашение терминала будет показываться с префиксом `(venv)`:

      (venv) user@ubuntu:~/my_python3_project$ python

После вышеперечисленного можно ставить пакеты через `pip` (а не через `pip3`), пользоваться интерпретатором Python с помощью `python`, а не `python3`.

После окончания работы, нужно деактивировать виртуальное окружение:

      (venv) user@ubuntu:~/my_python3_project$ deactivate

Также, после установки виртуального окружения, имеет смысл обновить нём же `pip`: `pip install --upgrade pip`

Внутри папки `venv` будет лежать файл `pyvenv.cfg`. Если нужно сделать так, чтобы глобально установленные пакеты также были доступны из виртуального окружения, то нужно прописать параметр `include-system-site-packages = true`.

Ссылки:
- [Установка и настройка среды разработки Python 3 в Ubuntu 18.04](https://netpoint-dc.com/blog/python-venv-ubuntu-1804/)


## Различные утилиты для работы с Python-кодом

- [Radon](https://pypi.org/project/radon) - подсчитывает множество метрик кода, цикломатическую сложность, легкость поддержки и т.п.
- [cohesion](https://pypi.org/project/cohesion/) - меряет сцепленность классов
- [eradicate](https://pypi.org/project/eradicate/) - удаляет закомментированный код из файлов
- [vulture](https://pypi.org/project/vulture/) - находит мертвый (неиспользуемый) код
- [isort](https://pypi.org/project/isort/) - красивая, единообразная сортировка операторов `import`
- [black](https://github.com/ambv/black) - The uncompromising Python code formatter
- [pydocstyle](https://pypi.org/project/pydocstyle/) - утилита статического анализа на соответствие docstrings соглашениям, принятым в сообществе
- [bandit](https://pypi.org/project/bandit/) - утилита находит распространенные антипаттерны безопасности в коде
- [Python One-Time Password Library](https://github.com/pyotp/pyotp) - библиотека для работы с двухфакторной авторизацией
- [pylint](https://www.pylint.org/) - линтер, самый старый, функциональный и сложный в настройке
- [flake8](https://pypi.org/project/flake8/) - линтер, новые проекты стоит начинать с ним
- [mypy](http://mypy-lang.org/) - статический анализатор
- [Pyre](https://pyre-check.org/) - статический анализатор


## Простой http-сервер на Python3

    python3 -m http.server 8000

или

    python -m http.server 8000 --bind 127.0.0.1

или

    python3 -m http.server --cgi


## Форматирование чисел с плавающей запятой

@todo добавить примеры!

- [Formatting floats to a specific number of significant digits in Python](http://randlet.com/blog/python-significant-figures-format/)


## Удаленный блокнот IPython Notebooks (!устарело, обновить! docker актуален)

На удаленной машине:

    ipython notebook --no-browser --port=8889

На локальной машине:

    ssh -N -f -L localhost:8888:localhost:8889 remote_user@remote_host

В браузере на локальной машине:

    http://localhost:8888/

- [Basic tutorial: how to use Jupyter Notebooks](https://www.datacamp.com/community/tutorials/tutorial-jupyter-notebook)
- [Remote Access to IPython Notebooks via SSH](https://coderwall.com/p/ohk6cg/remote-access-to-ipython-notebooks-via-ssh)

Поднять ноутбук с помощью Docker:

    sudo docker run --rm -it -p 8888:8888 -v "$(pwd):/home/jovyan/work" jupyter/base-notebook


Это минимальный ноутбук, в котором есть только сам Jupyter. Для запуска варианта, например, с `pandas`, нужно запустить:

	sudo docker run --rm -it -p 8888:8888 -v "$(pwd):/home/jovyan/work" jupyter/scipy-notebook

Также есть ноутбук с уже установленным Tensorflow и другие интересные сборки, см. https://hub.docker.com/u/jupyter

Подробнее можно почитать в справке: https://jupyter-docker-stacks.readthedocs.io/en/latest/index.html


## Различные ссылки (несортировано)


### Книги

- [Intermediate Python](https://www.gitbook.com/book/lancelote/intermediate-python/details)


### MySQL:

* http://toly-blog.ru/programming/python-recepty-druzhim-python-i-mysql/
* http://python.su/blog/public/2008/09/17/dostup-k-bazam-dannyih-python-and-mysql/


### Скачивание страниц:

* http://python.su/forum/viewtopic.php?id=6907
* http://whiteglasses.livejournal.com/112996.html
* http://blenderartists.org/forum/showthread.php?204431-Python-3-URLlib()


### Классы и ООП

* http://www.ibm.com/developerworks/ru/library/l-python_part_6/index.html


### Создание модулей и пакетов (modules and packages)

* [Python 201: Creating Modules and Packages](https://www.blog.pythonlibrary.org/2012/07/08/python-201-creating-modules-and-packages/)


### Логирование

- [Python Logging – Simplest Guide with Full Code and Examples](https://www.machinelearningplus.com/python/python-logging-guide/) - !!!
- [Логирование в Python](https://webdevblog.ru/logging-v-python/)
- [8 продвинутых возможностей модуля logging в Python, которые вы не должны пропустить](https://habr.com/ru/post/513966/)
- [Logging Cookbook](https://docs.python.org/3/howto/logging-cookbook.html)


## Портирование PHP на Python

- [Php2Python](http://www.php2python.com/)


### Регулярки:

* http://ru.wikisource.org/wiki/%D0%9F%D0%BE%D0%B3%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D0%B2_Python_3_(%D0%9F%D0%B8%D0%BB%D0%B3%D1%80%D0%B8%D0%BC)/%D0%A0%D0%B5%D0%B3%D1%83%D0%BB%D1%8F%D1%80%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%80%D0%B0%D0%B6%D0%B5%D0%BD%D0%B8%D1%8F
* http://docs.python.org/py3k/library/re.html
* http://www.linux.org.ru/forum/development/3804180


### bpython и python3 по умолчанию

* http://groups.google.com/group/bpython/browse_thread/thread/5dc4d455e8e5287e#
* http://otvety.google.ru/otvety/thread?tid=220fab22d6f36357&pli=1


### демон или служба на python в windows

* http://xgu.ru/wiki/Python#.D0.9A.D0.B0.D0.BA_.D1.81.D0.BE.D0.B7.D0.B4.D0.B0.D1.82.D1.8C_.D0.BF.D1.80.D0.BE.D0.B3.D1.80.D0.B0.D0.BC.D0.BC.D1.83-.D0.B4.D0.B5.D0.BC.D0.BE.D0.BD.3F
* http://ru.w3support.net/index.php?db=so&id=32404


### трейдинг на python

* http://pypi.python.org/pypi/marketwizard (оно же http://marketwizard.algomarkets.ru/moin.wsgi/MarketWizard, http://marketwizard.algomarkets.ru/moin.wsgi/%D0%A3%D1%87%D0%B5%D0%B1%D0%BD%D0%B8%D0%BA, также: http://www.ux.ua/a1493/?nt=102, http://www.linuxformat.ru/free-projects/marketwizard.phtml)
* http://sourceforge.net/projects/itrade/
* http://ta-lib.org/hdr_lnk.html
