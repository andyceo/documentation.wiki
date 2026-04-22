Ollama
======

Программа для инференса LLM-сетей на процессорах и GPU

- [Официальная траница](https://ollama.com/)
- [Github](https://github.com/ollama/ollama)


## Ручная установка

https://github.com/ollama/ollama/blob/main/docs/linux.mdx


## Настройка

Установить на удаленном хосте следующие переменные:

- `OLLAMA_ORIGINS`: `*` | `chrome-extension://*` | `moz-extension://*` (можно перечислить через запятую)
- `OLLAMA_MODELS`: `G:\AI\Ollama\models`
- `OLLAMA_HOST`: `0.0.0.0`
- `OLLAMA_MAX_LOADED_MODELS`: `3` (смотря сколько памяти у хоста и видеокарт, можно поставить `1`)
- `OLLAMA_KEEP_ALIVE`: `-1` (или: "10m", "24h", 3600 for seconds or -1 keep models forever)
- `OLLAMA_FLASH_ATTENTION`: `1` (нужно для использования квантизации контекста, отличной от дефолтной `q16_0`)
- `OLLAMA_KV_CACHE_TYPE`: `q8_0`
- `OLLAMA_MAX_QUEUE`: `512`
- `OLLAMA_NUM_PARALLEL`: `1`

Настройки, которые еще не ставил:

- `OLLAMA_CONTEXT_LENGTH`: `4096` (предпочитаю задавать для модели отдельно)
- `OLLAMA_NEW_ENGINE`:

В Linux эти переменные окружение лучше всего положить в файл `/etc/systemd/system/ollama.service.d/override.conf`:

```
[Service]
Environment="OLLAMA_HOST=0.0.0.0:11434"
#Environment="OLLAMA_ORIGINS=* | chrome-extension://* | moz-extension://*"
Environment="OLLAMA_MAX_LOADED_MODELS=1"
Environment="OLLAMA_KEEP_ALIVE=-1"
Environment="OLLAMA_FLASH_ATTENTION=1"
Environment="OLLAMA_KV_CACHE_TYPE=q8_0"
Environment="OLLAMA_NUM_PARALLEL=1"
```


## Полезные команды

- удалить все модели, которые соответствуют паттерну `<PATTERN>`:

        PATTERN="<PATTERN>"
        ollama ls | grep -i "${PATTERN}" | awk '{print $1}'  # сначала проверим, какие модели будут выбраны
        ollama rm $(ollama ls | grep -i "${PATTERN}" | awk '{print $1}' | xargs echo)  # затем удалим их


## Настройки моделей

Документация для modelfile: https://ollama.readthedocs.io/en/modelfile

Установка параметров: `/set parameter PARAMETER_NAME PARAMETER_VALUE`

Установка системного промпта: `/set system """PROMPT"""`

Железо + OS: 2080 Ti + 5060 Ti, Debian 13, Nvidia Driver Version: 580.95.05, CUDA Version: 13.0, Xorg reduced from GPUs


### Devstral 1.1 (2507)

Ссылки:

- [Unsloth model](hf.co/unsloth/Devstral-Small-2507-GGUF:UD-Q4_K_XL)
- [Unsloth recommended settings](https://docs.unsloth.ai/basics/tutorials-how-to-fine-tune-and-run-llms/devstral-how-to-run-and-fine-tune#official-recommended-settings)

Параметры для Unsloth (поддерживает изображения):
- `/set parameter repeat_penalty 1`
- `/set parameter temperature 0.1`  # recommended 0.15
- `/set parameter top_k 64`
- `/set parameter top_p 0.95`
- `/set parameter min_p 0.01`
- `/set parameter num_ctx 50912`  # q8_0, ollama v0.13, 50914 уже вылазит из GPU (former values: ollama v0.11.11: 45376, ollama pre v0.13: 45395)
- `/set system """PROMPT"""`  # установить системный промпт, взять отсюда [devstral.modelfile](ai/LLM/modelfiles/devstral.modelfile)


### Qwen3:30A3-Thinking

Скачать: `ollama pull hf.co/unsloth/Qwen3-30B-A3B-Thinking-2507-GGUF:UD-Q4_K_XL`

- `unsloth/qwen3-thinking:latest` - имя локальной модели в Ollama с этими настройками
- `/set parameter num_ctx 142336`  # q8_0, ollama v0.12.11 (142336 это ровно 139*1024 токенов, 142338 - вылезает из GPU), прошлое значение: ollama v0.11.7 45718


### Qwen3:32

Скачать: `ollama pull hf.co/unsloth/Qwen3-32B-GGUF:UD-Q4_K_XL`

- `/set parameter num_ctx 13228`  # q8_0, ollama v0.11.7, 2080Ti + 5060 Ti, Xorg reduced from GPUs

Скачать: `ollama pull hf.co/unsloth/Qwen3-32B-GGUF:UD-Q3_K_XL`

- `/set parameter num_ctx 20734`  # q8_0, ollama v0.11.7, 2080Ti + 5060 Ti, Xorg reduced from GPUs


### GPT-OSS:20b

- `/set parameter num_ctx 43386`  # q8_0, ollama v0.11.6, 2080Ti + 5060 Ti, Xorg reduced from GPUs


### Nemotron 3 Nano

Ссылки:
- [Unsloth model](hf.co/unsloth/Nemotron-3-Nano-30B-A3B-GGUF:UD-Q4_K_XL) | [Unsloth docs](https://unsloth.ai/docs/models/nemotron-3)

Параметры для Unsloth:
- `/set parameter temperature 0.6`  # recommended 1.0 for instruct mode 
- `/set parameter top_p 0.95`  # recommended 1.0 for instruct mode
- `/set parameter num_ctx 63552`  # q8_0, ollama v0.13.4 с точностью до 32 токенов


### Величина контекста моделей

Конфигурация железа: q8_0, ollama v0.12.11, 2080Ti + 5060 Ti, Xorg reduced from GPUs

- Magistral (2509): 45708
  - [Unsloth model](hf.co/unsloth/Magistral-Small-2509-GGUF:UD-Q4_K_XL)
  - [Unsloth recommended settings](https://docs.unsloth.ai/models/tutorials-how-to-fine-tune-and-run-llms/magistral-how-to-run-and-fine-tune)
- GLM-4-32: 22528


## Проверка моделей

Проверить что модель распознает картинку (здесь картинка - символ Ollama, приветливо махающий лапой):

```json
IMAGE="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"
curl http://127.0.0.1:11434/api/generate -d '{
  "model": "unsloth/devstral:latest",
  "prompt":"What is in this picture?",
  "stream": false,
  "images": ["${IMAGE}"]
}'
```

Можно раскодировать картинку чтобы посмотреть ее:


    echo "${IMAGE}" | base64 -d > /tmp/output_image.png
