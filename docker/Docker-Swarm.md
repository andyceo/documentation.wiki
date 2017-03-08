## Разворачиваем Docker Swarm

### Инициализация первого менеджера

    docker swarm init --advertise-addr [advertise ip]:2377

### Присоединение воркеров

    docker swarm join --token [token] [manager ip]:[manager port]

### Полезные команды

- Посмотрим список нод в кластере (выполнять только на машине-менеджере):

        docker node ls

- Посмотрим данные о ноде в человекочитаемом формате (выполнять только на машине-менеджере):

        docker node inspect <NODE-ID> --pretty

  Если нужен json-формат, уберите флаг `--pretty`.

- Уберем ноду-воркер из кластера (выполняется на машине-воркере):

        docker swarm leave

  После того, как нода-воркер покинула кластер, на ноде-менеджере можно выполнить команду

        docker node rm worker-node

  для удаления ноды из списка нод кластера (`docker node ls`).

- Посмотрим все сервисы, которые запущены в кластере (выполняется на менеджере):

        docker service ls

- Запустим простейший сервис:

        docker service create --replicas 1 --name helloworld busybox ping docker.com

- Теперь мы можем посмотреть детали запущенного сервиса:

        docker service inspect --pretty <SERVICE-ID>

- Посмотрим, какие именно ноды выполняют наш сервис:

        docker service ps <SERVICE-ID>

  Если мы зайдем на ноду, которая выполняет сервис, по ssh, и запустим команду `docker ps`, то сможем увидеть контейнер для этой задачи.

- Удалим сервис из кластера (выполняется на менеджере):

        docker service rm <SERVICE-ID>

- Запуск сервиса, объявленного в файле `docker-cloud.yml`:

        docker stack deploy --compose-file docker-cloud.yml stack_name

## Ссылки

- [Кластер Docker Swarm за 30 секунд](https://habrahabr.ru/company/centosadmin/blog/310606/)
- [Manage nodes in a swarm](https://docs.docker.com/engine/swarm/manage-nodes/)
- [Cloud stack file YAML reference](https://docs.docker.com/docker-cloud/apps/stack-yaml-reference/)
- [Compose file version 3 reference](https://docs.docker.com/compose/compose-file/)
- [Deploy Swarm Services with the new docker `stack` and a compose file!](http://jmkhael.io/deploy-swarm-services-with-the-new-docker-stack-and-a-compose-file-2/)
- [Deploy Docker Compose (v3) to Swarm (mode) Cluster](http://blog.terranillius.com/post/composev3_swarm/)
