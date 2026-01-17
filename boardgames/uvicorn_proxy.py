import sys
from importlib import import_module


def main():
    if len(sys.argv) < 2:
        print("Usage: python -m boardgames.uvicorn_proxy module:app [--host HOST] [--port PORT]")
        sys.exit(1)

    app_spec = sys.argv[1]
    try:
        module_name, attr = app_spec.split(":")
    except ValueError:
        print("Invalid app spec. Use module:attribute (e.g. boardgames.main:app)")
        sys.exit(1)

    try:
        mod = import_module(module_name)
    except Exception as e:
        print(f"Failed to import module {module_name}: {e}")
        sys.exit(1)

    if not hasattr(mod, attr):
        print(f"Module {module_name} has no attribute {attr}")
        sys.exit(1)

    app = getattr(mod, attr)

    host = "127.0.0.1"
    port = 8000
    args = sys.argv[2:]
    if "--host" in args:
        try:
            host = args[args.index("--host") + 1]
        except Exception:
            pass
    if "--port" in args:
        try:
            port = int(args[args.index("--port") + 1])
        except Exception:
            pass

    try:
        import uvicorn
    except ImportError:
        print("uvicorn is not installed in the current environment.")
        print("Install it with: pip install 'uvicorn[standard]'")
        sys.exit(1)

    uvicorn.run(app, host=host, port=port)


if __name__ == "__main__":
    main()
