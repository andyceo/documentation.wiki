#!/usr/bin/env python3
"""
Скрипт для генерации команды запуска llama-server.
Парсит конфигурацию динамически, сохраняя порядок параметров.
"""
import configparser
import os
import sys

# Жёстко заданные пути
MODEL_CACHE_DIR = "/home/andyceo/.cache/llama.cpp"
CONFIG_FILE = "llamacpp_presets.ini"


def parse_config(config_file: str) -> configparser.ConfigParser:
    """Парсит конфигурационный файл INI формата."""
    config = configparser.ConfigParser()
    config.optionxform = str  # Сохранять регистр ключей
    config.read(config_file, encoding='utf-8')
    return config


def get_value(config: configparser.ConfigParser, section: str, key: str) -> str:
    """Получает значение параметра из секции."""
    if section in config and key in config[section]:
        value = config[section][key]
        # Убираем комментарии (всё после ;)
        if ';' in value:
            value = value.split(';')[0].strip()
        return value.strip()
    return ""


def find_model_file(model_section: str) -> str:
    """Ищет файл модели по имени секции."""
    # Разбираем имя секции: unsloth/Qwen3.5-27B-GGUF:UD-Q5_K_XL
    # -> unsloth + Qwen3.5-27B-GGUF + UD-Q5_K_XL
    parts = model_section.split('/')
    if len(parts) != 2:
        raise ValueError(f"Неверный формат имени секции: {model_section}")

    repo, rest = parts
    if ':' in rest:
        model_name, quant = rest.split(':', 1)
    else:
        model_name, quant = rest, ""
    model_name = model_name.strip('_GGUF-')

    # Формируем возможные варианты имени файла
    # Вариант 1: repo_modelname_modelname-quant.gguf (как в реальности)
    candidates = [
        f"{repo}_{model_name}-GGUF_{model_name}-{quant}.gguf",
        f"{repo}_{model_name}_{model_name}-{quant}.gguf",
        f"{repo}_{model_name}_{model_name}_{quant}.gguf",
        f"{repo}_{model_name.replace('-', '_')}_{model_name.replace('-', '_')}_{quant}.gguf",
        f"{repo}_{model_name}:{quant}.gguf".replace(':', '_'),
    ]

    for candidate in candidates:
        model_path = os.path.join(MODEL_CACHE_DIR, candidate)
        if os.path.exists(model_path):
            return model_path

    raise FileNotFoundError(f"Не найден файл модели для '{model_section}' в {MODEL_CACHE_DIR}")


def find_mmproj(model_path: str) -> str:
    """Ищет mmproj файл в той же директории, что и модель."""
    model_name = os.path.basename(model_path)
    prefix = model_name[:model_name.find('GGUF')+4]

    # Ищем файлы mmproj в директории
    for f in os.listdir(os.path.dirname(model_path)):
        if f.startswith(f"{prefix}_mmproj") and f.endswith(".gguf"):
            return os.path.join(os.path.dirname(model_path), f)

    return ""


def is_flag_param(key: str, value: str) -> bool:
    """Определяет, является ли параметр флагом (без значения)."""
    flag_params = ['jinja', 'mlock', 'no-mmproj-offload', 'no-models-autoload', 'no-mmap', 'kv-unified']
    return key in flag_params and value.lower() == 'on'


def generate_command(config: configparser.ConfigParser, model_section: str, model_path: str, mmproj_path: str) -> str:
    """Генерирует команду запуска llama-server с динамическим парсингом параметров."""

    # Собираем параметры в порядке их появления в конфиге
    params_with_order = []
    seen_keys = set()

    # Проходим по секциям в порядке: сначала [*], потом модель
    for section in ['*', model_section]:
        if section not in config:
            continue

        for key, value in config[section].items():
            # Убираем комментарии
            if ';' in value:
                value = value.split(';')[0].strip()
            value = value.strip()

            if not value:
                continue

            # Секция модели перезаписывает глобальные параметры
            if section == model_section:
                if key in seen_keys:
                    params_with_order = [(k, v) for k, v in params_with_order if k != key]
                seen_keys.add(key)
                params_with_order.append((key, value))
            else:
                if key not in seen_keys:
                    params_with_order.append((key, value))
                    seen_keys.add(key)

    # Формируем команду
    cmd_parts = [
        "cd ~/Projects/llama.cpp/build/bin/;",
        f"./llama-server --host 0.0.0.0 --model {model_path}"
    ]

    if mmproj_path:
        cmd_parts.append(f"--mmproj {mmproj_path}")

    # Добавляем параметры в порядке из конфига
    for key, value in params_with_order:
        if key != 'hf':  # exclude some keys from result
            cli_arg = key.replace('_', '-')
            cmd_parts.append(f"--{cli_arg}" if is_flag_param(key, value) else f"--{cli_arg} {value}")

    # Алиас в конце
    cmd_parts.append(f"--alias {model_section}")

    return " ".join(cmd_parts)


def main():
    if len(sys.argv) != 2:
        print(f"Использование: {sys.argv[0]} <имя-модели>")
        print(f"Пример: {sys.argv[0]} unsloth/Qwen3.5-27B-GGUF:UD-Q5_K_XL")
        sys.exit(1)

    model_section = sys.argv[1]

    if not os.path.exists(CONFIG_FILE):
        print(f"Ошибка: Файл конфигурации '{CONFIG_FILE}' не найден", file=sys.stderr)
        sys.exit(1)

    config = parse_config(CONFIG_FILE)

    if model_section not in config:
        print(f"Ошибка: Секция '[{model_section}]' не найдена в конфигурации", file=sys.stderr)
        print(f"Доступные секции: {', '.join(config.sections())}", file=sys.stderr)
        sys.exit(1)

    try:
        model_path = find_model_file(model_section)
    except FileNotFoundError as e:
        print(f"Ошибка: {e}", file=sys.stderr)
        sys.exit(1)

    mmproj_path = find_mmproj(model_path)

    command = generate_command(config, model_section, model_path, mmproj_path)
    print(command)


if __name__ == "__main__":
    main()
