# app/main.py
from sanic import Sanic, json
from sanic.exceptions import SanicException

from app.routes.people import people_bp

app = Sanic("people-api")
app.blueprint(people_bp)


@app.get("/")
async def healthcheck(request):
    return json({"message": "People API running"})


@app.exception(SanicException)
async def handle_sanic_exceptions(request, exception):
    status_code = getattr(exception, "status_code", 500)
    return json({"error": str(exception)}, status=status_code)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000, dev=True)
