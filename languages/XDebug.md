## Описание параметров конфигурации XDebug 2.5.0

- **xdebug.max_nesting_level** Ограничивает рекурсию до указанной глубины вложенных вызовов, по достижении порогового значения принудительно завершает приложение. Начальная активизация `main()` для запуска программы считается первым фреймом. Пример: `xdebug.max_nesting_level=50`
- //

## Если все-таки не работает XDebug :)

... то можно вставить такой сниппет для получения стека вызовов:

    $bt = debug_backtrace();
    echo "<pre>";
    foreach ($bt as $k => $v) {
        echo $k . ' : ';
        foreach (array_keys($v) as $v2) {
            echo $v2 . ' ';
            if (in_array($v2, ['function', 'class', 'type'])) {
                echo $v[$v2];
            }
        }
        echo "\n";
    }
    echo "</pre>";
    die;

## Ссылки

- http://devzone.zend.com/1139/profiling-php-applications-with-xdebug/
- http://inroot.ru/2010-09/profiling-wit-xdebug.html
- https://www.ibm.com/developerworks/ru/library/os-php-xdebug/
