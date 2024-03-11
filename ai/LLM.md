LLM (Large Language Models)
===========================

## Проекты вокруг LLM

Программы, позволяющие хостить LLM (производить инференс):

- [Ollama](https://ollama.com/) ([Github](https://github.com/ollama/ollama))
    - Установить на удаленном хосте следующие переменные:
        - `OLLAMA_ORIGINS`: `*` | `chrome-extension://*` | `moz-extension://*` (можно перечислить через запятую)
        - `OLLAMA_MODELS`: `G:\AI\Ollama\models`
        - `OLLAMA_HOST`: `0.0.0.0`
- [MLC LLM](https://llm.mlc.ai/) ([Github](https://github.com/mlc-ai/mlc-llm))

Клиенты к моделям:

- [ShellGPT](https://github.com/TheR1D/shell_gpt): командная строка к ChatGPT (а также можно использовать Ollama-модели)
    - Устанавливать лучше через `pipx`: `pipx install shell-gpt[litellm]`
- [Maid - Mobile Artificial Intelligence Distribution](https://github.com/Mobile-Artificial-Intelligence/maid): мобильное приложение
- [Lumos](https://github.com/andrewnguonly/Lumos): браузерное расширение для того чтобы скормить локальной модели контент страницы
    - компиляция проекта выкачивает около 200Mb модулей, а сборка проекта делает папку размером 500-600 Мб!
    - ссылки на разные статьи о проекте доступны в конце его файла `README.md`
- [OdinRunes](https://github.com/leonid20000/OdinRunes): джава-клиент, позволяющий вести диалоги в обычном текстовом редакторе

Компании:

- [Hugging Face](https://huggingface.co/)
- [ProxyAPI](https://proxyapi.ru/): беспроблемный посредник для доступа к OpenAI ChatGPT (очень дорого для GPT4!)

Тесты моделей и соревнования:

- https://huggingface.co/spaces/lmsys/chatbot-arena-leaderboard

Руководства и статьи:

- [https://www.promptingguide.ai](https://www.promptingguide.ai/) (на русском: [Руководство по промпт-инжинирингу](https://www.promptingguide.ai/ru))
