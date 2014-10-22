====== httptunnel ======

Туннелирование траффика через файерволы.

**Тестировалось под Ubuntu 10.04 LTS.**
===== GNU httptunnel =====

  - Устанавливаем на сервере и на клиенте: <code bash>sudo aptitude install httptunnel</code>. Для случая, если клиент - Винда, качаем бинарники на [[http://www.nocrew.org/software/httptunnel.html|главной странице проекта]].
  - Настраиваем сервер: <code bash>sudo hts -F server.example.com:22</code> Это означает, что мы подняли туннель на 8888 публичном порту сервера server.example.com (кстати, вместо server.example.com можно использовать IP-адрес). 8888 - порт по умолчанию. Т.е., стукаясь на server.example.com:8888, туннель будет нас разворачивать на server.example.com:22. 22 - порт ssh. Чтобы настроить другой публичный порт, надо сделать наподобие: <code bash>sudo hts -F server.example.com:22 80</code> Тогда надо будет подсоединяться к публичному порту 80. Обратите внимание, что запускать надо из-под root (sudo), т.к. в Linux мы не можем работать с портами ниже 1024 без root.
  - Настраиваем клиент: <code bash>sudo htc -P proxy.corp.com:8080 -F 2222 server.example.com:8888</code> Обратите внимание на использование прокси, а также на то, что подсоединяться к туннелю мы должны по нестандартному порту 2222.
  - Соединяемся с сервером: <code bash>ssh -p2222 andyceo@localhost</code> Все должно работать.

Ссылки:
  * [[http://www.nocrew.org/software/httptunnel/faq.html|FAQ]]
