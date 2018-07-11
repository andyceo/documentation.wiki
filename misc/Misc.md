Совсем разное, которое не знаю, куда отнести.

- [В помощь админу](http://wiki.enchtex.info/)
- [Сетлинкс демо](http://poscli-demo.setlinks.ru/?action=login)
- [Сетлинкс код скачать](http://code.google.com/p/sl-positions-client/)
- Конвертация pdf в картинки (jpg, png):
        
        sudo aptitude install imagemagick
        convert -quality 100 input_file.pdf output_file.png
        
    А также можно рассмотреть `wkhtmltopdf` и [`athenapdf`](http://www.athenapdf.com/)

## host and hostname

- [Setting the Hostname & Fully Qualified Domain Name (FQDN) on Ubuntu 12.04 or CentOS 6.4](https://github.com/DigitalOcean-User-Projects/Articles-and-Tutorials/blob/master/set_hostname_fqdn_on_ubuntu_centos.md)
- [How to set the fully qualified domain name in 12.04?](http://askubuntu.com/questions/158957/how-to-set-the-fully-qualified-domain-name-in-12-04)


## Cloudflare

Нужно делать SSL и на оконечном сервисе тоже, чтобы соединение Cloudflare <-> защищаемый сервер тоже было под SSL. Также, для этого нужно выбать в разделе Crypto -> SSL -> Full (strict). Flexible может вызвать бесконечный редирект, если защищаемый сервер настроен на редирект с обычного HTTP на HTTPS (Flexible - запросы на защищаемый сервер всегда будут через HTTP).

Также, нельзя создавать SSL-сертификаты выше 3-го уровня (т.е. наподобие `*.services.example.com`) - только платно. Зато автоматически и бесплатно даются сертификат первого и всего второго уровня (`example.com` + `*.example.com`)

Итого:

- внимательно с SSL
- A-записи с шаблонами (wildcards) наподобие `*` - прокидываются "как есть", т.е. IP не защищается, а отдается напрямую. Защищать записи с шаблонами можно только на Enterprise-тарифе


## Github

Для взаимодействия с Github есть основные пути:

- Github App
- OAuth App
- Personal tokens
- Webhooks
- Services (устарел, рекомендуют перенести на webhooks)

Интересная ссылка, рассказывающая о первых трех вариантах: https://developer.github.com/apps/about-apps/


## Travis-ci

Ранее open-source аккаунты подключались на `travis-ci.org`, а приватные (платные) - на `travis-ci.com`, теперь же, в связи с устареванием Github Services, идет перенос на Github Apps, который на `travis-ci.com`, в том числе и открытых open-source проектов.

Ссылка с подробностями: https://docs.travis-ci.com/user/open-source-on-travis-ci-com/
