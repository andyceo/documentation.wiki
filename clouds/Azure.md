## Начало работы с Azure через Ansible

Создайте аккаунт. У вас должна быть подписка.

Затем, можно установить пакет для Python для работы с облаком Azure: `pip install azure==2.0.0rc5`. Для успешной работы Ansible нужна именно эта версия.

Затем установим набор модулей azure для Ansible: `pip install ansible[azure]`

Затем, нужно создать AD-приложение (Azure Active Directory Application) и предоставить ему полный доступ на подписку. Ansible будет работать с облаком через это приложение. Подробная инструкция находится тут: [Use portal to create an Azure Active Directory application and service principal that can access resources](https://docs.microsoft.com/en-us/azure/azure-resource-manager/resource-group-create-service-principal-portal). Сделать это можно из [веб-портала Azure](https://portal.azure.com/). Это приложение так же иногда называется **Service principal**.

Затем, нужно создать в домашней папке пользователя, из-под которого ведется работа, папку: `mkdir ~/.azure/`. В эту папку нужно положить файл `touch ~/.azure/credentials`, который будет содержать параметры доступа к ранее созданному AD-приложению:

    #[default]
    #subscription_id=12345678-1234-1234-1234-123456789012
    #client_id=12345678-1234-1234-1234-123456789012
    #secret=secret12345678secret
    #tenant=12345678-1234-1234-1234-123456789012

После этого, в ваш Asnible надо залить файлик для динамического Inventory. Например [такой](https://github.com/erjosito/Azure-Ansible-Examples/blob/master/azure_rm.py).

После этого в Ansible создаем тестовый плейбук: `touch azure_test.yml`:

    - name: Test Azure Soundchain inventory
      hosts: azure
      connection: local
      gather_facts: no
      tasks:
        - debug: msg="{{ inventory_hostname }} has powerstate {{ powerstate }}"
      tags:
        - azure_test

И можно запустить: `ansible-playbook -i inventory/azure_rm.py azure_soundchain.yml`

Дополнительную информацию по работе с Azure в Ansible можно посмотреть на странице [Getting Started with Azure](http://docs.ansible.com/ansible/latest/guide_azure.html)


## Azure CLI

Установка описана здесь: [Install Azure CLI 2.0](https://docs.microsoft.com/ru-ru/cli/azure/install-azure-cli?view=azure-cli-latest)

Поставим через Docker: `sudo docker run --rm -ti -v azure:/root azuresdk/azure-cli-python:2.0.18 az --version`. Версия 2.0.18 - последняя стабильная на момент написания этого документа (2017-09-24).

Обратите внимание, что Azure CLI пишет файлы в именованный том Docker `azure`. Нужно периодически создавать резервные копии этого тома.

Для упрощения работы, можно добавить алиас для вышеуказанной команды, в файл `~/.bash_aliases`:

    alias az='sudo docker run --rm -ti -v azure:/root azuresdk/azure-cli-python:2.0.18 az'

После этого, можно будет использовать Azure CLI так: `az --version`. Далее будем использовать именно короткую запись.

Теперь нужно залогиниться, либо под вашим пользователем, либо под service principal. Под пользователем: `az login` и следовать инструкциям, которые распечатала команда.

Если вы уже создали Service Principal, то давайте залогинимся используя его. Для этого, нам сначала нужно залогиниться как пользователь, чтобы иметь возможность выполнять команды: `az login`

Получим список всех AD-приложений: `az ad app list`

Получим информацию об интересующем нас приложении по его id: `az ad sp show --id 12345678-1234-1234-1234-1234567890123`

Залогинимся под Service Principal: `az login --service-principal -u 12345678-1234-1234-1234-1234567890123 --password {password} --tenant {tenant}`


## Развертываем кластер Docker Swarm внутри Azure

Создадим группу ресурсов (логическая группа, в которой выполняется развертывание и администрирование ресурсов Azure):

    az group create --name DockerSwarmResourceGroup --location westeurope

Создаем кластер:

    az acs create --name DockerSwarmCluster --orchestrator-type Swarm --resource-group DockerSwarmResourceGroup --generate-ssh-keys

В последующих инструкциях нужно будет заменить IPAddress на IP-адрес мастер-ноды Docker Swarm (в названии адреса будет `swarm-master-ip`).

Получим необходимые IP-адреса:

    az network public-ip list --resource-group DockerSwarmResourceGroup --query "[*].{Name:name,IPAddress:ipAddress}" -o table

Первый IP это адрес мастер-ноды, на которой будет установлен docker, а второй - это адрес пула (ingress-сети), на который мы будем слать запросы из внешнего мира.

Поднимем SSH-туннель к мастер-ноде кластера:

    ssh -p 2200 -i /var/lib/docker/volumes/azure/_data/.ssh/id_rsa -fNL 2375:localhost:2375 azureuser@IPAddress

Пропишем переменную окружения DOCKER_HOST, которая будет направлять наши docker-команды на Azure Docker Swarm Cluster, вместо локального демона docker:

    export DOCKER_HOST=:2375

Теперь можно разворачивать в Azure Docker Swarm Cluster свои приложения, используя `docker-compose.yml`-файлы или просто `docker` в командной строке. Обратите внимание, что для того чтобы эта переменная работала, нужно обязательно запускать `docker` без `sudo`. Тогда можно будет сочетать работу с локальным `docker` (используя `sudo`) и Azure Docker Swarm Cluster (без `sudo`).

Удалим кластер:

    az group delete --name DockerSwarmResourceGroup --no-wait


## Развертываем кластер для тестирования

Развернем такой же кластер, как и выше, чтобы свободно экспериментировать с ним. Ключи ssh будем использовать от ранее созданного кластера.

    az group create --name DockerSwarmTestNetResourceGroup --location eastus
    az acs create --name DockerSwarmTestNetCluster --orchestrator-type Swarm --resource-group DockerSwarmTestNetResourceGroup

Посмотрим список всех кластеров:

    az acs list --output table

Получим список всех кластеров внутри группы ресурсов `DockerSwarmTestNetResourceGroup`

    az acs list -g DockerSwarmTestNetResourceGroup --output table

Отображение сведений о кластере `DockerSwarmTestNetCluster` службы контейнеров внутри группы `DockerSwarmTestNetResourceGroup`:

    az acs show -g DockerSwarmTestNetResourceGroup -n DockerSwarmTestNetCluster --output list

Масштабирование кластера (увеличим количество агентов):

    az acs scale -g DockerSwarmTestNetResourceGroup -n DockerSwarmTestNetCluster --new-agent-count 4

Посмотрим FQDN имена мастер-ноды кластера:

    az acs list -g DockerSwarmTestNetResourceGroup --query '[*].{Master:masterProfile.fqdn,Agent:agentPoolProfiles[0].fqdn}' -o table

Создадим SSH-туннель к главному узлу кластера (замените `MasterFQDN` на то что вам выдала предыдущая команда) (подробнее можно посмотреть на странице [Создание удаленного подключения к кластеру Kubernetes, DC/OS или Docker Swarm](https://docs.microsoft.com/ru-ru/azure/container-service/dcos-swarm/container-service-connect)):

    sudo ssh -p 2200 -i /var/lib/docker/volumes/azure/_data/.ssh/id_rsa -fNL 2374:localhost:2375 azureuser@MasterFQDN

Установите переменную среды DOCKER_HOST. Так вы сможете выполнять команды Docker с Docker Swarm без указания имени узла:

    export DOCKER_HOST=localhost:2374

Развернем тестовый Docker Stack azurevote:

    docker-compose up -d -f docker-stack-azurevote.yaml

Откроем в браузере по домену агента, взятому из пункта про FQDN.


## Ссылки на документацию

- [Хранилище](https://docs.microsoft.com/ru-ru/azure/storage/)


## Команды Azure CLI

- Список всех поддерживаемых регионов:

        az account list-locations

    или
    
        az account list-locations --query "[].{Region:name}" -o table

- Создадим группу ресурсов (логический контейнер для ресурсов) в регионе `eastus`:

        az group create --name myResourceGroup --location eastus

- Создадим аккаунт хранения:

        az storage account create -n mystorageaccount -g myResourceGroup --location eastus --sku Standard_LRS --encryption blob

- Список всех Storage Accounts в виде удобной таблицы:

        az storage account list --query "[].{ID:name,Loc:location,Group:resourceGroup,SKU:sku.name}" -o table

- ...
