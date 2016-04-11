## Установка Jenkins из официального Docker-образа

    sudo docker run -d --name jenkins \
        --restart always
        -p 8080:8080 -p 50000:50000 \
        -v /data/jenkins:/var/jenkins_home \
        --env JAVA_OPTS=-Dhudson.footerURL=http://jenkins.example.com-Djava.awt.headless=true -Dhudson.security.csrf.requestfield=crumb \
        jenkins:2.0-beta-1

Не забудьте пробросить проксирующий nginx на порт 8080.

В первый запуск, нужно создать админ-пользователя.

## Перезапуск Jenkins

- (jenkins_url)/safeRestart - Завершает запущенные задачи. Новые задачи ставит в очередь и выполнит после перезагрузки.
- (jenkins_url)/restart - Рестартует, не ожидая завершения задач.

## Включение авторизации по LDAP

@todo
