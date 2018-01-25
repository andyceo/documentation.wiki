## Установка Jenkins из официального Docker-образа

    sudo docker run -d --name jenkins \
        --restart always
        -p 8080:8080 -p 50000:50000 \
        -v /data/jenkins:/var/jenkins_home \
        --env JAVA_OPTS=-Dhudson.footerURL=http://jenkins.example.com-Djava.awt.headless=true -Dhudson.security.csrf.requestfield=crumb \
        jenkins:2.0-beta-2

Не забудьте пробросить проксирующий nginx на порт 8080.

Также имейте в виду (особенно если вы используете образ на основе Alpine), что переменная `JAVA_OPTS` может называться по-другому в разных дистрибутивах Linux (`JENKINS_JAVA_OPTIONS`, например), а также `JAVA_OPTS` и `JENKINS_JAVA_OPTIONS` могут использоваться совместно, для разных настроек. Например для `jenkins/jenkins:lts-alpine`:

    JAVA_OPTS: -Dhudson.footerURL=https://jenkins.example.com -Dorg.apache.commons.jelly.tags.fmt.timeZone=Europe/Moscow
    JENKINS_JAVA_OPTIONS: -Djava.awt.headless=true -Dhudson.security.csrf.requestfield=crumb -Xms128m -Xmx512m

См. также [How to add Java arguments to Jenkins?](https://support.cloudbees.com/hc/en-us/articles/209715698-How-to-add-Java-arguments-to-Jenkins-)

В первый запуск, нужно создать админ-пользователя.

Можно установить из официального образа [jenkins](https://hub.docker.com/_/jenkins/), и с помощью Ansible-роли [andyceo.docker](https://galaxy.ansible.com/andyceo/docker/): [Ansible Docker config](https://github.com/andyceo/ansible-role-docker/blob/master/defaults/example_containers.yml).

## Перезапуск Jenkins

- (jenkins_url)/safeRestart - Завершает запущенные задачи. Новые задачи ставит в очередь и выполнит после перезагрузки.
- (jenkins_url)/restart - Рестартует, не ожидая завершения задач.

## Включение авторизации по LDAP

@todo

## Настройка SSH-slaves

Нужно поднять контейнер, который может собирать проект.

Затем, добавить новую ноду (jenkins-slave) в [список нод Jenkins](http://jenkins.example.com/computer/) (нода, на котором выполняется сам Дженкинс, называется master): см. https://wiki.jenkins-ci.org/display/JENKINS/Distributed+builds SSH-ключ можно не копировать, если используешь логин-пароль.


## Дергаем задачу (она же билд, таск) удаленно

Чтобы дернуть удаленно, понадобиться сделать POST-запрос с помощью CURL с токеном конкретного пользователя, т.е. задача будет выполняться из-под этого пользователя.

1. Note your user API Token (from /user/USER/configure).
2. Get your crumb:

    Предварительно объявим переменные:
        
        $USER=root
        $APITOKEN=abcdefg
        SERVER=jenkins.example.com
        
    Запросим crumb так:

        CRUMB=$(curl --user $USER:$APITOKEN http://$SERVER/crumbIssuer/api/xml?xpath=concat\(//crumbRequestField,%22:%22,//crumb\))

    Или так:
    
        curl -s 'http://$USER:$APITOKEN@$SERVER/crumbIssuer/api/xml?xpath=concat(//crumbRequestField,":",//crumb)'

    этот crumb - будет статичным, его можно передавать, чтобы дергать другие задачи
    
        curl -v --data "token=citilink.ru&GIT_TAG=v3.21.0" -H crumb:441fd843209bb0e6902ddb678171bc3e --user $USER:$APITOKEN http://$SERVER/job/myjob/buildWithParameters
        
    или:
    
        curl -X POST -H crumb:441fd843209bb0e6902ddb678171bc3e --user $USER:$APITOKEN http://$SERVER/job/myjob/buildWithParameters?token=citilink.ru&GIT_TAG=v3.21.0

См.

- https://wiki.jenkins-ci.org/display/JENKINS/Remote+access+API
- https://wiki.jenkins-ci.org/display/JENKINS/Parameterized+Build


## Нвстраиваем задачу чтобы она дергалась только по тегу

- Репозиторий: Git
- Refspec: +refs/tags/*:refs/remotes/origin/tags/*
- Branches to build: origin/tags/*
