import os

from waitress import serve

from app import create_app

app = create_app()


if __name__ == "__main__":
    use_waitress = os.getenv("USE_WAITRESS", "false").lower() == "true"
    host = os.getenv("HOST", "127.0.0.1")
    port = int(os.getenv("PORT", "5000"))

    if use_waitress:
        serve(app, host=host, port=port)
    else:
        app.run(host=host, port=port, debug=app.config.get("DEBUG", False))
