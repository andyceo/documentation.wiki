## Скачать официальную версию Windows 10

- https://www.microsoft.com/ru-ru/software-download/windows10ISO

Хеши образов показываются после того, как будет сформирована ссылка на закачку образа.

Ссылки:

- [Есть ресурс](https://msdn.rg-adguard.net/) где выкладываются хеш-суммы, полученные по подписке.
- [Как проверить контрольную сумму дистрибутива Windows](https://www.outsidethebox.ms/10527/)


## Ставим время UTC

Если нужно использовать Windows на машине, на которой время в BIOS установлено в UTC, то можно использовать следующий код:

```
Windows Registry Editor Version 5.00

[HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Control\TimeZoneInformation]
"RealTimeIsUniversal"=dword:00000001
```

Запишите его в файл `utc.reg` и нажмите два раза на данном файле. Разрешите внести данные в реестр Windows. Перезагрузитесь. Синхронизируйте время снова.


## Английский язык по умолчанию

Можно настроить в интерфейсе.


## Перенос диспетчера загрузки Windows на USB флешку

Запустить PowerShell от имени администратора. Затем выполнить следующее:

1. Выполните команду: `diskpart`
2. Выведем список дисков в системе: `list disk` (* в столбце Gpt указывает, что данный диск содержит такую таблицу разделов)
3. Выберем жесткий диск: `select disk 0` и выведем список разделов на нем: `list volume`
4. Создадим необходимые разделы на флешке:
    - выбираем флешку: `select disk 1`
    - очистка содержимого диска `clean`
    - создаем на USB флешке основной раздел,  в данном  случае размером 1 Гб: `create partition primary size=1000`
    - форматируем его: format
    - выбираем первый раздел на флешке: `select partition 1`
    - помечаем раздел активным: `active`
    - выведем список томов еще раз: `list volume`
    - выберем его: `select volume 3`
    - назначим ему свободную букву диска, например G: `assign letter=G`
    - удостоверимся, что разделу на флешке присвоена буква G: `list volume`
    - Выход из утилиты `diskpart`: `exit`
5. Скопируем файлы среды загрузки на флешку: `bcdboot c:\Windows /l en-us /s g:`
6. Запишем на флешку загрузочный код для обеспечения загрузки `bootmgr` (диспетчера загрузки Windows): `bootsect /nt60 g: /mbr /force`
7. Перезагружаемся

Источник: https://zametkiit.ru/2016/04/%D0%B7%D0%B0%D0%B3%D1%80%D1%83%D0%B7%D0%BA%D0%B0-windows-78-%D1%81-gpt-%D1%80%D0%B0%D0%B7%D0%B4%D0%B5%D0%BB%D0%B0%D0%BC%D0%B8-%D0%BD%D0%B0-%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B5-bios-%D0%B1/


## Грузим UEFI/GPT версию Windows 10 на системе с BIOS/MBR

Вышеописанный метод **"Перенос диспетчера загрузки Windows на USB флешку"** можно использовать, чтобы запустить Windows 10, установленной на современном компьютере с UEFI и с дисковой разметкой GPT, на устаревшем компьютере только с BIOS-загрузчиком. Для этого понадобятся две флешки: первая это установочная флешка с какой-либо версией Windows 10, сделанная с возможностью грузиться через BIOS (MBR), а вторая - пустая, которая и будет позже использована для загрузки через BIOS и последующей загрузки Windows 10 с диска. В команде `bcdboot` путь, откуда берутся файлы `c:\Windows`, должен указывать на диск с уже установленной системой Windows 10, которую мы и пытаемся загрузить с помощью этого метода. Ну и внимательно следить, на какую флешку переносится диспетчер загрузки Windows 10.

Вкратце последовательность действий такая:

1. Изготовить загрузочную флешку (чтобы она грузилась через BIOS/MBR)
2. Очистить вторую флешку (на которую будет размещен загрузчик)
3. Подключить диск с уже установленной Windows
4. Загрузиться с загрузочной флешки
5. В меню выбрать "Перенос диспетчера загрузки Windows на USB флешку"
6. Исполнить инструкцию **"Перенос диспетчера загрузки Windows на USB флешку"**
7. Перезагрузить компьютер со второй флешки. Должна сразу загрузиться Windows 10 с диска.

Источник: https://zametkiit.ru/2016/04/%D0%B7%D0%B0%D0%B3%D1%80%D1%83%D0%B7%D0%BA%D0%B0-windows-78-%D1%81-gpt-%D1%80%D0%B0%D0%B7%D0%B4%D0%B5%D0%BB%D0%B0%D0%BC%D0%B8-%D0%BD%D0%B0-%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B5-bios-%D0%B1/


## Работа в PowerShell

- Ошибка внутри консоли PowerShell: выполнение сценариев отключено в этой системе. [Исправить](https://ru.stackoverflow.com/questions/935212/powershell-%d0%b2%d1%8b%d0%bf%d0%be%d0%bb%d0%bd%d0%b5%d0%bd%d0%b8%d0%b5-%d1%81%d1%86%d0%b5%d0%bd%d0%b0%d1%80%d0%b8%d0%b5%d0%b2-%d0%be%d1%82%d0%ba%d0%bb%d1%8e%d1%87%d0%b5%d0%bd%d0%be-%d0%b2-%d1%8d%d1%82%d0%be%d0%b9-%d1%81%d0%b8%d1%81%d1%82%d0%b5%d0%bc%d0%b5):

      Set-ExecutionPolicy RemoteSigned  # ответить A на все вопросы
      Set-ExecutionPolicy Default # вернуть политику к дефолтным значениям


## Установка SSH 

Установка OpenSSH на Windows 10 и подсоединение к Windows 10 через ssh.

- [Подключение к Windows 10 через SSH](https://vmblog.ru/podklyuchenie-k-windows-cherez-ssh/) - не работает ибо Мелкософт заблокировал обновления и скачивание программ из России
- [Win32-OpenSSH](https://github.com/PowerShell/Win32-OpenSSH) - есть версия для 64 бит - можно вручную установить сервер OpenSSH
  - [Инструкция по установке](https://github.com/PowerShell/Win32-OpenSSH/wiki/Install-Win32-OpenSSH)
  - [Еще одна: How to Install an OpenSSH Server/Client on A Windows 2016 Server](https://hostadvice.com/how-to/web-hosting/windows/how-to-install-an-openssh-server-client-on-a-windows-2016-server/)


## Изменить размер подкачки (swap file), настроить переменные окружения

Run -> sysdm.cpl


## Удаление штатных приложений Windows, которые используют GPU

- Удалить "Связь с телефоном": `get-appxpackage *Microsoft.YourPhone* | remove-appxpackage`
- Удалить SearchApp (https://answers.microsoft.com/en-us/windows/forum/all/how-do-you-disable-searchappexe-from-running-so/c4cb54ae-0763-4160-90fc-4913620b276b):

    The previous answer is unlikely to work because Cortana keeps searchapp.exe running all the time (causing cpus to get hot).

    The following commands worked for me. You have to paste them into in Administrator-level Command Prompt again and again until the timing is right and the "move" works.
    
    cd %windir%\SystemApps
    taskkill /f /im SearchApp.exe
    move Microsoft.Windows.Search_cw5n1h2txyewy Microsoft.Windows.Search_cw5n1h2txyewy.old

- Удалить Cortana (делать из-под админа): `Get-AppxPackage -allusers Microsoft.549981C3F5F10 | Remove-AppxPackage`

Для очистки видеопамяти:

taskkill /im explorer.exe /f
taskkill /im dwm.exe /f
taskkill /im ApplicationFrameHost.exe /f
taskkill /im ShellExperienceHost.exe /f
taskkill /im TextInputHost.exe /f
taskkill /im SearchApp.exe /f
