## Ссылки

- [Официальная страница MongoDB](http://www.mongodb.com/)
- [Маленькая книга о MongoDB](http://jsman.ru/mongo-book/index.html)

## Разное

- Если вы меняете имя коллекции в коде MongoEngine (имя модели), когда будете обновлять имя коллекции в Mongo (`db.current_collection_name.renameCollection("new_collection_name")`) ([документация метода db.collection.renameCollection](https://docs.mongodb.com/manual/reference/method/db.collection.renameCollection/)), не забудьте после этого обновить имя класса `_cls` на новое имя класса модели MongoEngine в каждом документе новой коллекции, иначе выборки с помощью MongoEngine работать не будут.

- Посмотреть текущую информацию о сервере можно с помощью метода `db.serverStatus()`. Текущие соединения и простую статистику по ним можно посмотреть используя нужное поле `connections`: `db.serverStatus().connections`
