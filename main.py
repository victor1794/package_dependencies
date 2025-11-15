import argparse
import json
import os
import sys
from urllib.parse import urlparse


def error(msg):
    print(f"Ошибка: {msg}", file=sys.stderr)
    sys.exit(1)


def validate_package_name(value):
    if not isinstance(value, str) or not value.strip():
        error('Некорректное значение "package_name": требуется непустая строка')
    return value


def validate_repository(value):
    if not isinstance(value, str) or not value.strip():
        error('Некорректное значение "repository": требуется строка')

    parsed = urlparse(value)
    if parsed.scheme and parsed.netloc:
        return value

    if not os.path.exists(value):
        error(f'Файл/путь репозитория не найден: "{value}"')

    return value


def validate_repo_mode(value):
    allowed = {"local", "remote", "test"}
    if value not in allowed:
        error(
            f'Некорректное значение "repo_mode": "{value}". '
            f"Допустимые варианты: {', '.join(allowed)}"
        )
    return value


def validate_output_image(value):
    if not isinstance(value, str) or not value.strip():
        error('Некорректное значение "output_image": требуется непустая строка')

    if not value.lower().endswith((".png", ".jpg", ".jpeg", ".svg")):
        error(
            'Некорректное имя выходного файла: требуется одно из расширений '
            '(.png, .jpg, .jpeg, .svg)'
        )
    return value


def load_config(path):
    if not os.path.exists(path):
        error(f'Конфигурационный файл не найден: "{path}"')

    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
    except json.JSONDecodeError:
        error("Файл конфигурации повреждён: некорректный JSON")

    return data


def main():
    parser = argparse.ArgumentParser(description="Dependency graph tool (stage 1)")
    parser.add_argument("config", help="Путь к JSON-конфигурации")
    args = parser.parse_args()

    config = load_config(args.config)

    package_name = validate_package_name(config.get("package_name"))
    repository = validate_repository(config.get("repository"))
    repo_mode = validate_repo_mode(config.get("repo_mode"))
    output_image = validate_output_image(config.get("output_image"))

    print(f"package_name={package_name}")
    print(f"repository={repository}")
    print(f"repo_mode={repo_mode}")
    print(f"output_image={output_image}")


if __name__ == "__main__":
    main()
