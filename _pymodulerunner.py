import sys
import os
from importlib.util import spec_from_file_location, module_from_spec
from pathlib import Path

def load_module_from_path(path):
    path = Path(path).resolve()
    module_name = path.stem

    spec = spec_from_file_location(module_name, path)
    if (spec is None) or (spec.loader is None):
        raise ImportError(f"Err: cant load: {path}")

    module = module_from_spec(spec)
    sys.modules[module_name] = module
    spec.loader.exec_module(module)
    return module

def is_venv_env() -> bool:
    return os.environ.get("VIRTUAL_ENV") is not None

if __name__ == "__main__":
    if not is_venv_env():
        print("ERROR: .venv not activated")
        print('Please run "source .venv/bin/activate"')
        sys.exit()

    if len(sys.argv) >= 2:
        mod = load_module_from_path(sys.argv[1])
    else:
        print("HELP:")
        print("pymodulerunner <path/to/pythonfile.py> <args_any_count> ...")
        print(":")