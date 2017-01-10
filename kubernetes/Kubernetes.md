## Примерный путь, чтобы пощупать Kubernetes

Все дальнейшие инструкции происходят в консоли на каком-либо компьютере с Ubuntu 16.04


### Установка minikube

Выбираем последний релиз: https://github.com/kubernetes/minikube/releases

    wget https://github.com/kubernetes/minikube/releases/download/v0.13.0/minikube_0.13-0.deb
    sudo dpkg -i minikube_0.13-0.deb

Выведем помощь:

    minikube

Посмотрим версию:

    minikube version

Или нужно установить так:

    curl -Lo minikube https://storage.googleapis.com/minikube/releases/v0.13.1/minikube-linux-amd64 && chmod +x minikube && sudo mv minikube /usr/local/bin/

Подробные инструкции по установке можно найти тут: https://github.com/kubernetes/minikube/releases


#### Установка minikube на Windows

Скачать файл `minikube-linux-amd64`, переименовать в `minikube.exe` и положить в папку `C:\Windows`


### Установка kubectl
    
Поставим утилиту kubectl:

    curl -Lo kubectl https://storage.googleapis.com/kubernetes-release/release/v1.4.5/bin/linux/amd64/kubectl && chmod +x kubectl && sudo mv kubectl /usr/local/bin/
    
Так предлагают установить `kubectl` с [официального сайта](http://kubernetes.io/docs/user-guide/prereqs/)

    curl -LO https://storage.googleapis.com/kubernetes-release/release/$(curl -s https://storage.googleapis.com/kubernetes-release/release/stable.txt)/bin/linux/amd64/kubectl

Посмотрим версию minikube:

    kubectl version


#### Установка kubectl на Windows
    
- Сначала нужно узнать актуальную версию, это можно сделать так:

    curl -s https://storage.googleapis.com/kubernetes-release/release/stable.txt

- Потом скачаем актуальную версию файла:

    http://storage.googleapis.com/kubernetes-release/release/{VERSION}/bin/windows/amd64/kubectl.exe

- Файл `kubectl.exe` нужно положить в папку `C:\Windows`


### Установка кластера

Посмотрим, какие релизы кубернетеса есть:

    minikube get-k8s-versions
    
Начнем установку кластера:
    
    minikube start
    
Если нужно запустить это из-под Windows, то сначала нужно задать соответствующие переменные окружения:

    minikube start --docker-env HTTP_PROXY=http://$YOURPROXY:PORT --docker-env HTTPS_PROXY=https://$YOURPROXY:PORT
    
Если вы перед этим прокинуди SOCKS-прокси через ssh, то делаем так:

    minikube start --docker-env HTTP_PROXY=http://127.0.0.1:4444 --docker-env HTTPS_PROXY=https://127.0.0.1:4444
    
Или можно подменить URL c ISO-образом:

    minikube start --iso-url http://example.com/minikube-0.7.iso
   
Эта команда поставит VirtualBox, скачает образ minikube и запустит виртуальную машину с ней. Убедимся в этом:
   
    VBoxManage list vms
    VBoxManage list runningvms
   
Посмотрим версию kubectl:

    kubectl version
    
Команда выведет версию как клиента (самой утилиты kubectl), так и сервера (видимо, утилиты kubelet, которая крутится внутри виртуальной машины)

Выведет информацию о кластере:

    kubectl cluster-info
    
Получим:

    Kubernetes master is running at https://192.168.99.100:8443
    KubeDNS is running at https://192.168.99.100:8443/api/v1/proxy/namespaces/kube-system/services/kube-dns
    kubernetes-dashboard is running at https://192.168.99.100:8443/api/v1/proxy/namespaces/kube-system/services/kubernetes-dashboard
    
    To further debug and diagnose cluster problems, use 'kubectl cluster-info dump'.

Здесь видим адрес панели управления кластером Kubernetes и DNS.
 
Посмотрим на существующие ноды:

    kubectl get nodes

Получим:

    NAME       STATUS    AGE
    minikube   Ready     19h
    
Запустим первое приложение kubernetes-bootcamp (создадим Deployment)
    
    kubectl run kubernetes-bootcamp --image=docker.io/jocatalin/kubernetes-bootcamp:v1 --port=8080
    
Посмотрим список всех Deployments:

    kubectl get deployments

Посмотрим, на каком Pod выполняется приложение:

    export POD_NAME=$(kubectl get pods -o go-template --template '{{range .items}}{{.metadata.name}}{{"\n"}}{{end}}')
    echo Name of the Pod: $POD_NAME

Получим:

    Name of the Pod: kubernetes-bootcamp-2459150396-rxaxp

По умолчанию приложения видны только внутри Kubernetes кластера. Поэтому прокинем прокси, чтобы мы могли "видеть" приложение:
 
    kubectl proxy

Получим:

    Starting to serve on 127.0.0.1:8001

Для того, чтобы продолжить работу, придется запустить другой терминал. В этом терминале снова положим в переменную $POD_NAME имя пода, в котором выполняется наше приложение:

    export POD_NAME=$(kubectl get pods -o go-template --template '{{range .items}}{{.metadata.name}}{{"\n"}}{{end}}')
    echo Name of the Pod: $POD_NAME

И запросим наше приложение через curl:

    curl http://localhost:8001/api/v1/proxy/namespaces/default/pods/$POD_NAME/

Не работает! URL - это путь к API пода.

Список всех подов:

    kubectl get pods
    
Подробная информация о подах (показывает, какие контейнеры крутятся внутри пода, и с какими параметрами они запущены):

    kubectl describe pods

Посмотреть логи контейнеров внутри пода:

    kubectl logs $POD_NAME
    
где $POD_NAME - это имя пода, можно найти из примеров выше.

Выполним команду `env` внутри контейнера (он один в поде, поэтому не надо уточнять имя контейнера)

    kubectl exec $POD_NAME env

Запустим терминальный сеанс в контейнере с нашим приложением:
    
    kubectl exec -ti $POD_NAME bash

И находясь внутри контейнера с приложением, можно распечатать его код:

    cat server.js
    
Получим список всех сервисов:

    kubectl get services

Теперь сделаем сервис с нашим контейнером (подом)

    kubectl expose deployment/kubernetes-bootcamp --type="NodePort" --port 8080

Здесь используется тип сервиса NodePort (прокидывание порта на всех нодах).

    kubectl get services

Теперь покажет новый сервис.

Посмотрим подробную информацию о сервисе:

    kubectl describe services/kubernetes-bootcamp

Сохраним порт ноды в переменной:

    export NODE_PORT=$(kubectl get services/kubernetes-bootcamp -o go-template='{{(index .spec.ports 0).nodePort}}')
    echo NODE_PORT=$NODE_PORT
    
Если мы посмотрим все деплойментс:

    kubectl describe deployment
    
То увидим что для нашего Deployment уже создана метка `run=kubernetes-bootcamp`. Мы можем выбрать по этой метке все поды?

    kubectl get pods -l run=kubernetes-bootcamp
    
И мы можем сделать то же самое и для сервисов:

    kubectl get services -l run=kubernetes-bootcamp
    
Получим имя пода и сохраним в переменной:

    export POD_NAME=$(kubectl get pods -o go-template --template '{{range .items}}{{.metadata.name}}{{"\n"}}{{end}}')       
    echo Name of the Pod: $POD_NAME

Пометим под новой меткой:

    kubectl label pod $POD_NAME app=v1

Убедимся, что метка появилась:

    kubectl describe pods $POD_NAME
    
Выберем поды, помеченные новой меткой:

     kubectl get pods -l app=v1
     
Улалим сервис:

    kubectl delete service -l run=kubernetes-bootcamp

Команда

    kubectl get services
    
покажет, что сервиса больше нет.


### Установка кластера под Windows

Посмотрим доступные версии Kubernetes:

    minikube get-k8s-versions
    
Установим, явно задав версию:

    minikube.exe start --kubernetes-version="v1.5.1" --vm-driver="virtualbox" --show-libmachine-logs --alsologtostderr


## Ссылки

- [Tutorial : Getting Started with Kubernetes on your Windows Laptop with Minikube](https://rominirani.com/tutorial-getting-started-with-kubernetes-on-your-windows-laptop-with-minikube-3269b54a226#.orx7k9a6k)
