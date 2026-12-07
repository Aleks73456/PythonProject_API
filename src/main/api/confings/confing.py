import os
from pathlib import Path
from typing import Any


class Confing:
    _isinstance = None
    _dictionary = {}

    def __new__(cls):
        if cls._isinstance is None:
            cls._isinstance = super(Confing, cls).__new__(cls)

            confing_path = Path(__file__).parents[4] / "resources" / "urls.properties"

            if not confing_path.exists():
                raise FileNotFoundError(f'{confing_path} does not exist')

            with open(confing_path, 'r') as f:
                for line in f:
                    if "=" in line:
                        key, value = line.split("=")
                        cls._dictionary[key] = value.strip()

        return cls._isinstance

    @staticmethod
    def fetch(key:str, default_value: Any = None) -> Any:
        return Confing()._dictionary.get(key, default_value)




