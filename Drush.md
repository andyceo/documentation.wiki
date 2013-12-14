====== Drush - the Drupal Shell ======

**Тестировалось на Ubuntu 10.04, Ubuntu 10.10, Drush 4.4**


===== Установка Drush =====

  - В Ubuntu лучше всего поставить в папку ''/usr/local/share'': <code bash>cd /usr/local/share</code>
  - Смотрим последнюю версию и выполняем распаковку последней версии Drush: <code bash>sudo git clone --branch 7.x-4.x http://git.drupal.org/project/drush.git</code>
  - Извлекаем стабильную версию из тега в отдельную ветку: <code bash>sudo git checkout -b 7.x-4.4 7.x-4.4</code>
  - После этого надо создать символическую ссылку ''drush'' в директории ''/usr/local/bin'', указывающую на файл ''/usr/local/share/drush/drush''
  - При первом запуске, Drush захочет получить себе в ''../includes'' pear-пакет [[http://pear.php.net/package/Console_Table|Console_Table]]. Поскольку Drush мы установили из-под sudo, то первый раз его надо надо запустить из-под root: <code bash>sudo drush</code> Иначе пакет не может быть записан из-за отсутствия прав доступа. Получив вывод что все ок, можно приступать к настройке. **Но можно установить PEAR и установить Console_Table через PEAR, тогда Drush не будет себе его скачивать, а будет использовать тот, который есть в системе.** <code bash>sudo pear install Console_Table</code>


Также можно установить Drush из репозиториев: ''sudo aptitude drush'', но тут установится ''drush'' ветки ''2.x'' (можно также прописать ppa Брайана Мерсера: https://launchpad.net/~brianmercer/+archive/drush.) Upd. В Ubuntu 11.04 в пакетах находится drush 4.4, на 06.08.2011 - это самая свежая версия. Можно ставить оттуда.

Также можно (и скорее всего это самый правильный способ) установить drush с помощью pear:
<code bash>
sudo pear channel-discover pear.drush.org
sudo pear install drush/drush
</code>

Также можно поставить Drush в папку пользователя: ''cd ~'' В этом варианте, нужно удостовериться, что у файла ''~/drush/drush'' и ''drush.php'' стоят права на выполнение. Затем, создать симлинк на файл ''~/drush/drush'' в папке ''usr/local/bin''. (Еще народ говорит, что можно поставить ''drush'' в папку ''/usr/lib/drush/'') После этого ''drush'' можно использовать, но лучше его сначала настроить.


===== Установка дополнительных команд Drush =====

Команды можно устанавливать следующими путями:
  - В директории, указанной в опции --include.
  - Вместе с каким-либо вашим модулем. Если команда зависит от модуля, то это лучший способ.  
  - В папке ''.drush'' вашей домашней директории. Имейте в виду, что возможно, вам придется создать эту папку вручную.
  - В папке ''commands'' самого drush, например ''/usr/share/drush/commands'' или ''/usr/local/share/drush/commands''

Установим [[http://drupal.org/project/drush_make|Drush Make]]:
<code bash>cd /usr/local/share/drush/commands
sudo git clone --branch 6.x-2.x http://git.drupal.org/project/drush_make.git
sudo git checkout -b 6.x-2.2 6.x-2.2
</code>


===== Настройка =====

  * Создадим в папке своего пользователя, директорию для хранения пользовательских настроек: <code bash>mkdir ~/.drush</code>
  * Для указания того, что надо брать все из CVS, создадим в этой папке файл ''drushrc.php'' следующего содержания: <code bash>cd .drush
touch drushrc.php</code> <file php drushrc.php><?php
$options['r'] = '/var/www/drupal6';
$options['package-handler'] = 'cvs';</file>В качестве возможных значений package-handler'ов могут быть: wget, cvs, git_drupalorg
  * Также можно и нужно использовать алиасы, настраиваемые в файле ''aliases.drushrc.php''. <code bash>touch ~/.drush/aliases.drushrc.php</code>


Команды drush выполняются в определенном контексте. Этот контекст - определенный сайт. Чтобы команды относились к одному конкретному сайту, нужно перейти в директорию этого сайта - ''{drupaldir}/sites/mysite''

Проверить контекст можно командой ''drush status''.

**Ссылки:**

  * [[http://drupal.org/node/477684|Drush - Drupal Shell utility]]
  * [[http://drupal.org/node/670460|Using drush to synchronize and deploy sites]]
  * [[http://activelamp.com/blog/drush-hidden-gem-drupal|Drush: The hidden gem of Drupal.]]
  * [[http://ninjagirl.com/posts/013/installing-drush-windows|Installing Drush on Windows]]
  * [[http://blog.shvetsov.com/2009/09/installing-multi-site-drupal-from-cvs.html|Installing multi-site Drupal from CVS using Drush]]
  * [[http://www.lullabot.com/articles/new-features-drush-3|New features in Drush 3]]