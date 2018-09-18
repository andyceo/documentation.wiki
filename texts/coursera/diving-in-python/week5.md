### Процессы и потоки

Документация:

- [python multiprocessing](https://docs.python.org/3.6/library/multiprocessing.html)
- [threading](https://docs.python.org/3.6/library/threading.html)
- [concurrent.futures](https://docs.python.org/3/library/concurrent.futures.html)

[Слайды](https://d3c33hcgiwev3.cloudfront.net/_85478192ef5fcee4732430eba1e62e41_01_process_and_threads_export.slides.html?Expires=1537401600&Signature=gMs7jyfJLmG1es5sHB6Acad9UsZowcUesHTRazyxfjWcxecXz8n8fI57IsydH8DIk4Xi-5rCeHZSp~26Lj1qkn31Nyi5hy43aWO~J0b6FhFXX4~hl8cynFjwNzDAO3oFlaCfPc36A~aVNCL~pw5jmaaSM~sHsxW0YlRCNrRupQA_&Key-Pair-Id=APKAJLTNE6QMUY6HBC5A)


#### Процесс и его характеристики

- Что такое процесс?
- Какие процессы запущены в ОС?
- Как запустить python процесс?
- Что делает процесс во время исполнения?

#### Характеристики процесса:

- Идентификатор процесса, PID
- Объем оперативной памяти
- Стек (вызовы функций, локальные переменные)
- Список открытых файлов
- Ввод/вывод


    # простой Python процесс
    
    import time
    import os
    
    pid = os.getpid()
    
    while True:
        print(pid, time.time())
        time.sleep(2)

    > $ python ex1.py
    > 15468 1488521934.518766
    > 15468 1488521936.520758
    > 15468 1488521938.522762
    > ...

#### Создание процесса на Python

- Как создать дочерний процесс?
- Как работает системный вызов fork?
- Модуль multiprocessing


##### Создание процесса на Python
    
    import time
    import os
    
    pid = os.fork()
    if pid == 0:
        # дочерний процесс
        while True:
            print("child:", os.getpid())
            time.sleep(5)
    else:
        # родительский процесс
        print("parent:", os.getpid())
        os.wait()
    
    > $ python ex2.py
    > parent: 14689
    > child: 14690

##### Память родительского и дочернего процесса
    
    import os
    
    foo = "bar"
    
    if os.fork() == 0:
        # дочерний процесс
        foo = "baz"
        print("child:", foo)
    else:
        # родительский процесс
        print("parent:", foo)
        os.wait()
    
    > $ python ex3.py
    > parent: bar
    > child: baz

##### Файлы в родительском и дочернем процессе

    # $ cat data.txt
    # example string1
    # example string2
    
    import os
    
    f = open("data.txt")
    foo = f.readline()
    
    if os.fork() == 0:
        # дочерний процесс
        foo = f.readline()
        print("child:", foo)
    else:
        # родительский процесс
        foo = f.readline()
        print("parent:", foo)
    
    > $ python ex4.py
    > parent: example string2
    > child: example string2

##### Создание процесса, модуль multiprocessing

    from multiprocessing import Process
    
    def f(name):
        print("hello", name)
    
    p = Process(target=f, args=("Bob",))
    p.start()
    p.join()
    
    > $ python ex5.py
    > hello Bob

##### Создание процесса, модуль multiprocessing (через наследование)

    from multiprocessing import Process
    
    class PrintProcess(Process):
        def __init__(self, name):
            super().__init__()
            self.name = name
    
        def run(self):
            print("hello", self.name)
    
    p = PrintProcess("Mike")
    p.start()
    p.join()
    
    > $ python ex6.py
    > hello Mike


#### Создание потоков

- Что такое поток
- Создание потоков, модуль threading
- Использование ThreadPoolExecutor

#### Создание потоков

- Поток напоминает процесс
- У потока своя последовательность инструкций
- Каждый поток имеет собственный стек
- Все потоки выполняются в рамках процесса
- Потоки разделяют память и ресурсы процесса
- Управлением выполнением потоков занимается ОС
- Потоки в Python имеют свои ограничения

##### Создание потока

    from threading import Thread
    
    def f(name):
        print("hello", name)
    
    th = Thread(target=f, args=("Bob",))
    th.start()
    th.join()
    
    > $ python ex1.py
    > hello Bob

##### Создание потока (наследование)

    from threading import Thread
    
    class PrintThread(Thread):
        def __init__(self, name):
            super().__init__()
            self.name = name
    
        def run(self):
            print("hello", self.name)
    
    th = PrintThread("Mike")
    th.start()
    th.join()
    
    > $ python ex2.py
    > hello Mike

##### Пул потоков, concurrent.futures.Future

    from concurrent.futures import ThreadPoolExecutor, as_completed
    
    def f(a):
        return a * a
    
    # .shutdown() in exit
    with ThreadPoolExecutor(max_workers=3) as pool:
        results = [pool.submit(f, i) for i in range(10)]
    
        for future in as_completed(results):
            print(future.result())
    
    $ python ex3.py
    0
    1
    4
    9
    ...
