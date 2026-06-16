llama.cpp
=========


## Установка в Debian 13

Проект предоставляет Linux-сборку только для процессора. Собрать под NVidia (CUDA) можно самому: https://github.com/ggml-org/llama.cpp/blob/master/docs/build.md

    sudo apt install cmake libgcrypt-dev libcurl4-openssl-dev libssl-dev

Полезный параметр: `-DLLAMA_BUILD_UI=OFF`

```bash
git clone https://github.com/ggml-org/llama.cpp
cd llama.cpp
cmake -B build -DGGML_CUDA=ON -DLLAMA_BUILD_BORINGSSL=OFF -DLLAMA_BUILD_LIBRESSL=OFF -DLLAMA_CURL=OFF -DLLAMA_OPENSSL=ON -DCMAKE_CUDA_COMPILER=/usr/local/cuda/bin/nvcc
cmake --build build --config Release --parallel $(($(nproc) / 2))
```

APP=./llama-cli
APP=./llama-server


## Запуск

cd ~/Projects/llama.cpp/build/bin 
./llama-server ../../../documentation.wiki/ai/LLM/llamacpp_presets.ini -hf
