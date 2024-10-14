pipx
====

Установка свежих Python-приложений в изолированных окружениях.


## Установка

    sudo apt update
    sudo apt install pipx
    pipx ensurepath
    sudo pipx ensurepath --global # optional to allow pipx actions with --global argument

Установка приложений: `pipx install <application>`


## Полезные приложения

- `pycowsay` - простая программа, выводящая в консоль говорящую корову
- `gnome-extensions-cli` - менеджер расширений Gnome
- `shell-gpt[litellm]` - LLM в консоли
- `yt-dlp` - может загружать видео с ютуба и прочие медиа-файлы с других ресурсов тоже. [Настйрока](yt-dlp.md)
- `ansible-lint`: [утилита](https://ansible.readthedocs.io/projects/lint/) для проверки качества ansible-ролей, плейбуков и пр.
- `oterm`: текстовый терминал для [Ollama](Ollama) (работы с LLM)
- `rich-cli`: раскраска любых файлов (колорайзер)
