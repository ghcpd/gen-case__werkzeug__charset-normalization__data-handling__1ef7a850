import json
import os

from coolmagic.utils import export
from coolmagic.utils import Response

from werkzeug.utils import get_content_type
from werkzeug.utils import redirect
from werkzeug.utils import send_from_directory


#: The directory containing public/static assets for the coolmagic app.
PUBLIC_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "public")


@export("/", template="static/index.html")
def index():
    pass


@export("/about", template="static/about.html")
def about():
    pass


@export("/broken")
def broken():
    raise RuntimeError("that's really broken")


@export("/api/info")
def site_info():
    """Return site metadata as a JSON response with proper content type
    negotiation. Uses the framework's ``get_content_type`` helper so
    that the charset parameter is included whenever the MIME type calls
    for it.
    """
    data = {
        "name": "Cool Magic",
        "version": "1.0",
        "endpoints": ["/", "/about", "/api/info"],
    }
    content_type = get_content_type("application/json", "utf-8")
    return Response(
        json.dumps(data, indent=2),
        content_type=content_type,
    )


@export("/files/<path:filename>")
def serve_file(filename):
    """Serve a file from the public assets directory.

    Delegates to werkzeug's ``send_from_directory`` which performs safe
    path joining and content-type detection via ``get_content_type``.
    """
    from coolmagic.helpers import request

    return send_from_directory(PUBLIC_DIR, filename, request.environ)


@export("/about-us")
def legacy_about():
    """Redirect the legacy ``/about-us`` URL to the canonical ``/about``
    page.  Uses the framework's ``redirect`` helper which generates an
    informative HTML fallback body with the target URL.
    """
    return redirect("/about")


@export(None, template="static/not_found.html")
def not_found():
    """
    This function is always executed if an url does not
    match or a `NotFound` exception is raised.
    """
    pass
