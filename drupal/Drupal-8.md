## Как импортировать данные с помощью модуля Migrate? ##

Создать:

- source
- process
- destination
- migration
- написать yml-файлик


### Источники: ###

  - [IMP](https://groups.drupal.org/imp)
  - [Migration API in Drupal 8](https://drupal.org/node/2127611)
  - [Writing D6 to D8 config entities migrations](https://groups.drupal.org/node/387488)
  - [chx's sandbox: IMP](https://drupal.org/sandbox/chx/2105305)


## Вопрос-ответ ##
- Как использовать свой Symfony2 бандл в модуле Drupal?
  - [symfony2 bundle as module](https://drupal.org/node/1880196)
- Ресурсы по Drupal 8?
  - [Лучшие ресурсы для начала работы с Drupal 8](http://habrahabr.ru/company/first/blog/205754/)
- Как использовать Ajax-формы?
  1. В элементе формы, на изменения которого нужно реагировать аяксом, реализовать свойство `#ajax`.
  2. Написать php-коллбек в классе формы, который будет возвращать тот элемент страницы, который нужно перерисовать. В коллбеке нужно возвращать только тот элемент, который планируется перестроить. Не надо пытаться изменить `$form` и `$form_state`.
  3. Вся перестройка формы осуществляется только в конструкторе формы, в зависимости от переданных в форму параметров (`$form_state`)
  4. Примеры:
    - форма экспорта **ConfigSingleExportForm** (`\Drupal\config\Form\ConfigSingleExportForm`)
- Как в своем модуле предоставить блок?
  - Нужно написать плагин блока. Он представляет из себя php-файл с классом плагина. Класс описан аннотацией блокового плагина. php-файл нужно положить в папку `yourmodule/lib/Drupal/yourmodule/Plugin/Block/YourModuleBlock.php`. Примеры:
    - **UserLoginBlock** (`\Drupal\user\Plugin\Block\UserLoginBlock`)
    - **BookNavigationBlock** (`\Drupal\book\Plugin\Block\BookNavigationBlock`)
- Какой StorageController использовать для своей сущности?
  - Для простой сущности без полей - простой контроллер по умолчанию `DatabaseStorageController`.
  - Для сущности, у которой поля определяются через `baseFieldDefinitions()`, нужно использовать `FieldableDatabaseStorageController`.
- Как создать свою сущность?
  1. class YourEntity extends ContentEntityBase implements YourEntityInterface {
  2. class Slide extends ContentEntityBase { - предпочтительный вариант
  3. class Slide extends Entity {
- Необходимые контроллеры сущности (без каких можно обойтись)?
 - Необходим только StorageController
- Как определить поля в сущности? 
  - Через реализацию метода baseFieldDefinitions($entity_type). Все получаемые поля являются типа FieldItemList
  - Поле uuid - обязательное для любой сущности. распределенный первичный ключ
- Где пример самого чистого кода сущностей?
  - CustomBlock.php