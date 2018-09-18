## Ссылки

- [Документация Python](https://docs.python.org/3/)
- [CPython](https://github.com/python/cpython)
- [PEP 8](https://www.python.org/dev/peps/pep-0008/)
- [autopep8](https://pypi.python.org/pypi/autopep8) - позволяет автоматически приводить код к виду, соответствующему PEP 8
- [PyPI (Python Package Index)](https://pypi.python.org/pypi)
- [Коллекция хороших библиотек для решения всевозможных задач на GitHub](https://github.com/vinta/awesome-python)
- [Русскоязычный Stackoverflow по Python](https://ru.stackoverflow.com/questions/tagged/python)
- https://pythonworld.ru/samouchitel-python
- https://metanit.com/python/tutorial/
- [Таблица cоответствия консольных команд Windows и Linux](https://white55.ru/cmd-sh.html)


## Базовые типы

[Слайды](https://d3c33hcgiwev3.cloudfront.net/_7ab638d78b9f0a4de4cbd20249a02688_basic_types_numbers.slides.html?Expires=1537401600&Signature=gk-lndawhCx5nIPel-UH6UspuTg7pFuwSs5h4UODqYBCf5FVdc0xncY9tJnpTM8LYmInpaU9qd4sESkJgS05wVNAM9T2YJbQS-ZKHVGPKAe~zTCmbGjCdLsb4fVAVFE38mucaDOMu59i~tBwoxngsQMdk--Yg9gSYVvOfdjgxjk_&Key-Pair-Id=APKAJLTNE6QMUY6HBC5A)

### Целые числа (int)

    num = 13
    print(num)
    # 13
    
    num = 0
    print(num)
    # 0
    
    num = -10
    print(num)
    # -10

    num = 100_000_000
    print(num)    
    # 100000000


#### Встроенная функция type

    num = 13
    print(type(num))    
    # <class 'int'>


### Вещественные числа (float)

    num = 13.4
    print(num)
    # 13.4
    
    num = 0.0
    print(num)
    # 0.0
    
    num = -10.2
    print(num)
    # -10.2
    
    num = 100_000.000_001
    print(num)
    # 100000.000001
    
    # 1.5 умножить на 10 в степени 2
    num = 1.5e2
    print(num)
    # 150.0


#### Конвертация типов:

    num = 150.2
    print(type(num))
    # <class 'float'>
    
    num = int(num)
    print(num, type(num))
    # 150 <class 'int'>
    
    num = float(num)
    print(num, type(num))
    # 150.0 <class 'float'>


### Комплексные числа (complex)

    num = 14 + 1j

    print(type(num))
    print(num.real)
    print(num.imag)
    
    #<class 'complex'>
    #14.0
    #1.0



Модуль decimal для работы с вещественными числами с фиксированной точностью

Модуль fractions для работы с рациональными числами


### Основные операции с числами

#### Сложение:

    1 + 1
    # 2
    
    1 + 2.0
    # 3.0

#### Вычитание:

    10 - 1
    # 9
    
    4.2 - 1
    # 3.2

#### Деление:

    10 / 2
    # 5.0

Делить на 0 нельзя:

    2 / 0
    
    ---------------------------------------------------------------------------
    ZeroDivisionError                         Traceback (most recent call last)
    <ipython-input-11-ae0c5d243292> in <module>()
    ----> 1 2 / 0
    
    ZeroDivisionError: division by zero
    
#### Умножение:

    4 * 5.25
    # 21.0

#### Возведение числа в степень:

    2 ** 4
    # 16

#### Целочисленное деление:

    10 // 3
    # 3

#### Остаток от деления:

    10 % 3
    # 1

#### Порядок операций в выражениях с числами:

    print(10 * 3 + 3)
    # 33
    
    print(10 * (3 + 3))
    # 60

#### Побитовые операции:

    x = 4
    y = 3
    
    print("Побитовое или:", x | y)
    print("Побитовое исключающее или:", x ^ y)
    print("Побитовое и:", x & y)
    print("Битовый сдвиг влево:", x << 3)
    print("Битовый сдвиг вправо:", x >> 1)
    print("Инверсия битов:", ~x)
    
    # Побитовое или: 7
    # Побитовое исключающее или: 7
    # Побитовое и: 0
    # Битовый сдвиг влево: 32
    # Битовый сдвиг вправо: 2
    # Инверсия битов: -5

#### Задача: найти расстояние между двумя точками в декартовых координатах.

distance

Решение:

    x1, y1 = 0, 0
    x2 = 3
    y2 = 4

    distance = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5
    print(distance)

    # 5.0

#### Меняем местами значения 2-х переменных:

    a = 100
    b = 200
    print(a, b)
    # 100 200
    
    a, b = b, a
    print(a, b)
    # 200 100

Вместо `x, y = 0, 0`:

    x = y = 0
    x += 1
    
    print(x)
    # 1
    
    print(y)
    # 0

Но нужно помнить об отличии изменяемых (mutable) и неизменяемых (immutable) типов:

    x = y = []
    x.append(1)
    x.append(2)
    
    print(x)
    # [1, 2]
    
    print(y)
    # [1, 2]

В этом видео:

- Поговорили о базовых численных типах в Python
- Рассмотрели математические операции с численными типами
- Узнали о конвертации типов
- Затронули тему изменяемых и неизменяемых объектов в Python


## Логические типы (bool)

[Слайды](https://d3c33hcgiwev3.cloudfront.net/_7ab638d78b9f0a4de4cbd20249a02688_basic_types_bool.slides.html?Expires=1537401600&Signature=WmM8IoWaZmKNAkzBFIgnNAHoBqIq2LToFQ88IJKgjg4FNTxh63sWC9tARUYDBfuTCsJ5Odls2UxsPMwOIrVE3oZqx8BnWb1ogv3v9HWvrXl8QDGgLMApLoSmi87tU0Wf9haUbelCq8Zdc-7uyNId8-WzDtt~CdiZHGmNfx8XkHg_&Key-Pair-Id=APKAJLTNE6QMUY6HBC5A)

    result = True
    print(type(result))
    # <class 'bool'>

Оператор "равно":

    13 == 13
    # True

Оператор "не равно":

    1 != 2
    # True


Операторы сравнения:

    print(3 > 4)
    # False
    
    print(3 <= 3)
    # True
    
    print(6 >= 6)
    # True
    
    print(6 < 5)
    # False
    
    x = 2
    print(1 < x < 3)
    # True

Конвертация типов:

    bool(12)
    # True
    
    bool(0)
    # False


### Логические выражения

Логическое "и":

    x, y = True, False
    print(x and y)
    # False

Логическое "или":

    x, y = True, False
    print(x or y)
    # True

Логическое отрицание:

    y = False
    print(not y)
    # True

Составные логические выражения:

    x, y, z = True, False, True
    result = x and y or z
    print(result)
    # True

    x = 12
    y = False
    print(x or y)
    # 12

    x = 12
    z = "boom"
    print(x and z)
    # boom

Задача: определить високосный год или нет?

Год является високосным если он кратен 4, но при этом не кратен 100, либо кратен 400.

    year = 2017
    is_leap = year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)
    print(is_leap)
    # False

    import calendar
    print(calendar.isleap(1980))
    # True

В этом видео:

- Поговорили о типе bool в Python
- Рассмотрели логические операторы
- Посмотрели на составные логические выражения

## Базовые типы: строки и байтовые строки

[Слайды]()

## Базовые типы: объект None

[Слайды]()

## Конструкции управления потоком

[Слайды]()

## Пример на управление потоком

[Слайды]()
