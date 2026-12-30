from litellm import Router
from pathlib import Path
import yaml


def build_router(config_path: str) -> Router:
    config = yaml.safe_load(Path(config_path).read_text())
    return Router(model_list=config["model_list"])
