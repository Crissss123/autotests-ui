import platform
import sys
from config import settings


def create_allure_environment_file():
    items = [f'{key}={value}' for key, value in settings.model_dump().items()]
    os_line = f'os_info={platform.system()}, {platform.release()}'
    version_line = f'python_version={sys.version}'

    properties = '\n'.join([*items, os_line, version_line])

    settings.allure_results_dir.mkdir(parents=True, exist_ok=True)
    env_file = settings.allure_results_dir.joinpath('environment.properties')

    with open(env_file, 'w', encoding='utf-8') as file:
        file.write(properties)