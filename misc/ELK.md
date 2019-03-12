## Elasticsearch

- Проверить Elasticsearch после установки:

        curl http://localhost:9200

- Список индексов и их псевдонимов в кратком виде:

        curl http://localhost:9200/_aliases?pretty=true

- В развернутом:
        
        curl 'http://localhost:9200/_cat/indices?v&pretty=true'

    Кавычки обязательны, иначе `bash` выдаст ошибку.

- В контексте шардов:

        curl 'http://localhost:9200/_cat/shards?v&pretty=true'

- Проверить здоровье:

        curl 'http://localhost:9200/_cat/health?v&pretty=true'

- Проверить состояние кластера:

        curl 'http://localhost:9200/_cluster/state?pretty=true'

Вместо `localhost` вставьте имя сервера, где работает Elasticsearch.

Терминология:

- нода - процесс с данными и настройками. Даже одна нода - это кластер
- документ - это какой-то json-объект
- индекс - это аналог базы данных. Коллекция документов
- тип - аналог таблицы в бд. Произвольное имя, описывающее похожие по структуре документы. Документы в индексе можно организовать по типам
- маппинг - схема документа, которая получается (автоматически) при индексировании документа в Elasticsearch
- все служебные ключи (поля) начинаются с подчеркивания. ключ `_source` содержит оригинал проиндексированного документа, его сохранение можно отключить, по нему все равно ничего не ищется

Ссылки по теме удаления (чистки) устаревших данных:

- [configure TTL in elastic search with index template](https://stackoverflow.com/questions/40945275/configure-ttl-in-elastic-search-with-index-template)
- [Curator Reference [5.5] » Examples » delete_indices](https://www.elastic.co/guide/en/elasticsearch/client/curator/current/ex_delete_indices.html)
- [Github: Elastic Curator](https://github.com/elastic/curator)
- [Curator Reference [5.5] » Running Curator » Singleton Command Line Interface](https://www.elastic.co/guide/en/elasticsearch/client/curator/current/singleton-cli.html)

Ссылки:

- [Краткое введение в Elasticsearch](https://dotsandbrackets.com/quick-intro-elasticsearch-ru/)


## Filebeat

- [Filebeat](https://www.elastic.co/products/beats/filebeat)

Filebeat работает на основе двух компонентов: старатели (`inputs`, в прошлом `prospectors`, [переименовано](https://github.com/elastic/beats/pull/6078) с версии Filebeat 6.3) и сборщики (`harvesters`). Старатели отвечают за управление сборщиками и нахождение всех источников из которых сборщикам нужно читать. Сборщики читают каждый файл строку за строкой и посылают контент в выходной поток, а также ответственны за открытие и закрытие файлов.

Конфиг-файл расположен тут: `/etc/filebeat/filebeat.yml`. В докер-образе, тут: `/usr/share/filebeat/filebeat.yml`.

Можно добавлять поля к ... ивенту? мессаджу? каждая строчка, прочитанная сборщиком, является ивентом? мессаджем?


## Logstash

- [Logstash Reference](https://www.elastic.co/guide/en/logstash/current/index.html)
- [Grok filter plugin](https://www.elastic.co/guide/en/logstash/6.4/plugins-filters-grok.html)
- [Beats input plugin](https://www.elastic.co/guide/en/logstash/current/plugins-inputs-beats.html)
- [Configuring Logstash for Docker](https://www.elastic.co/guide/en/logstash/current/docker-config.html)

Logstash используется для сбора данных из разрозненных источников и нормализации данных для принимающей стороны по вашему выбору.

У Logstash два типа конфигурационных файлов: конфигурационные файлы pipeline, которые задают обрабатываюший pipeline, и файлы настроек, которые определяют конкретные параметры что контролируют старт и выполнение Logstash.


### Настроим Logstash для сбора данных из Filebeat

Для этого, создайте пайплайн, вставьте в конфигурацию плагины входа, выхода и фильтра.




## Securing Filebeat-Logstash Connection

- [Logstash Authentication with SSL certificates](https://benjaminknofe.com/blog/2018/07/08/logstash-authentication-with-ssl-certificates/)
- [The ELK Stack with Beats: Securing the Beats-to-Logstash Connection](https://www.gilesorr.com/blog/elkbeats-beats-secure.html)
- [Secure communication with Logstash by using SSL](https://www.elastic.co/guide/en/beats/filebeat/current/configuring-ssl-logstash.html)


## Docker

- [Install Elasticsearch with Docker](https://www.elastic.co/guide/en/elasticsearch/reference/current/docker.html)
- [Running Kibana on Docker](https://www.elastic.co/guide/en/kibana/current/docker.html)
- [Running Logstash on Docker](https://www.elastic.co/guide/en/logstash/current/docker.html)


## Другие полезные ссылки

- [Getting started with the Elastic Stack](https://www.elastic.co/guide/en/elastic-stack-get-started/6.4/get-started-elastic-stack.html)
- [Elastic Stack and Product Documentation](https://www.elastic.co/guide/index.html)
- [The Complete Guide to the ELK Stack – 2018](https://logz.io/learn/complete-guide-elk-stack/)
- [How to Deploy the ELK Stack in Production](https://logz.io/blog/deploy-elk-production/)
- [Учимся работать с Elasticsearch](https://xakep.ru/2015/06/11/elasticsearch-tutorial/)
- [Docker Logging with the ELK Stack – Part One](https://logz.io/blog/docker-logging/)
- [LOG Centralization : Using Filebeat and Logstash](https://medium.com/tensult/log-centralization-using-filebeat-and-logstash-11640f77cf70)
- [Kibana: окно в Elasticsearch](https://dotsandbrackets.com/visualize-kibana-ru/)
- [Awesome Elasticsearch](https://github.com/dzharii/awesome-elasticsearch)
