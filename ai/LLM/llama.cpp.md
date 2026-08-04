llama.cpp
=========


## Установка в Debian 13

Проект предоставляет Linux-сборку только для процессора. Собрать под Nvidia (CUDA) можно самому: https://github.com/ggml-org/llama.cpp/blob/master/docs/build.md

    sudo apt install cmake libgcrypt-dev libcurl4-openssl-dev libssl-dev

Полезные параметры: 

- `-DLLAMA_BUILD_UI=OFF` - если надо чтобы фронтенд не собирался
- `-DLLAMA_USE_PREBUILT_UI=OFF` - если надо чтобы фронтенд вообще не собирался
- `-DGGML_VULKAN=ON` - включить бекенд Vulkan при сборке
- `-DGGML_CUDA=ON` - включить бекенд CUDA при сборке
- `-DGGML_BACKEND_DL=ON` - динамическая загрузка бекендов

Просмотр доступных устройств

    ./llama-cli --list-devices

Запуск с указанием устройств

    ./llama-cli -m model.gguf --device cuda0,vulkan0 -ngl 99


### CUDA

Нужен установленный CUDA Toolkit

Установим NVIDIA Collective Communications Library (NCCL) (иначе llama.cpp выдает предупреждение, что производительность будет субоптимальной)

    sudo apt install libnccl2 libnccl-dev


### Vulkan

    sudo apt install libvulkan-dev glslc spirv-headers

Для получения полной среды разработки рекомендуется Использование LunarG Vulkan SDK и требуется выполнение source ./vulkan_sdk/setup-env.sh после установки


### Компиляция

Конфигурация для Debian 13, свежие актуальные драйвера Nvidia + старая AMD карта (Vulkan):

    cmake -B build -DGGML_CUDA=ON -DGGML_VULKAN=ON -DLLAMA_BUILD_BORINGSSL=OFF -DLLAMA_BUILD_LIBRESSL=OFF -DLLAMA_CURL=OFF -DLLAMA_OPENSSL=ON -DGGML_RPC=ON -DCMAKE_CUDA_COMPILER=/usr/local/cuda/bin/nvcc

Конфигурация для компиляции на устаревшей системе, и без сборки фронтенда:

Для CUDA 12.9, возможно, придется пропатчить: https://github.com/ggml-org/llama.cpp/blob/master/docs/build.md#cuda (также нужно будет пропатчить и в строках 5978–6010, что не указано в данной инструкции)

    cmake -B build -DGGML_CUDA=ON -DGGML_VULKAN=OFF -DLLAMA_BUILD_BORINGSSL=OFF -DLLAMA_BUILD_LIBRESSL=OFF -DLLAMA_CURL=OFF -DLLAMA_OPENSSL=ON -DGGML_RPC=ON -DLLAMA_BUILD_UI=OFF -DLLAMA_USE_PREBUILT_UI=OFF -DCMAKE_CUDA_COMPILER=/usr/local/cuda/bin/nvcc

```bash
git clone https://github.com/ggml-org/llama.cpp
cd llama.cpp
cmake -B build -DGGML_CUDA=ON -DGGML_VULKAN=ON -DLLAMA_BUILD_BORINGSSL=OFF -DLLAMA_BUILD_LIBRESSL=OFF -DLLAMA_CURL=OFF -DLLAMA_OPENSSL=ON -DGGML_RPC=ON -DCMAKE_CUDA_COMPILER=/usr/local/cuda/bin/nvcc
cmake --build build --config Release --parallel $(($(nproc) / 2))
```

APP=./llama-cli
APP=./llama-server


## Запуск

cd ~/Projects/llama.cpp/build/bin 
./llama-server ../../../documentation.wiki/ai/LLM/llamacpp_presets.ini -hf
