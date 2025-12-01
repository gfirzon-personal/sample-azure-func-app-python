import logging
import azure.functions as func

# This creates the function app object
app = func.FunctionApp()

@app.function_name(name="Health")          # Function name (shows in logs/portal)
@app.route(route="health", auth_level=func.AuthLevel.ANONYMOUS)
def health_function(req: func.HttpRequest) -> func.HttpResponse:
    logging.info("HTTP trigger 'Health' received a request.")

    name = req.params.get("name")
    if not name:
        try:
            body = req.get_json()
        except ValueError:
            body = {}
        name = body.get("name")

    if not name:
        return func.HttpResponse(
            "Please pass a 'name' in the query string or JSON body.",
            status_code=400,
        )

    return func.HttpResponse(
        f"Hello, {name}! (from Python Azure Function)",
        status_code=200,
        mimetype="text/plain",
    )
