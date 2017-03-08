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

## Ссылки

- [Кластер Docker Swarm за 30 секунд](https://habrahabr.ru/company/centosadmin/blog/310606/)
- [Manage nodes in a swarm](https://docs.docker.com/engine/swarm/manage-nodes/)
