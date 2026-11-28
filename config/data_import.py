
import os
import secrets
import tempfile

from django.conf import settings
from django.core.management import call_command
from django.http import HttpResponse
from django.middleware.csrf import get_token
from django.views.decorators.http import require_http_methods


@require_http_methods(["GET", "POST"])
def import_data(request):
    if request.method == "GET":
        csrf_token = get_token(request)

        return HttpResponse(f"""
            <h2>Food Cravings - Data Import</h2>
            <form method="POST" enctype="multipart/form-data">
                <input type="hidden" name="csrfmiddlewaretoken"
                       value="{csrf_token}">

                <p>Import token:</p>
                <input type="password" name="token" required>

                <p>Select backup JSON:</p>
                <input type="file" name="fixture" accept=".json" required>

                <br><br>
                <button type="submit">Import Data</button>
            </form>
        """)

    expected_token = os.environ.get("DATA_IMPORT_TOKEN", "")
    supplied_token = request.POST.get("token", "")

    if not expected_token or not secrets.compare_digest(
        supplied_token, expected_token
    ):
        return HttpResponse("Invalid import token.", status=403)

    uploaded_file = request.FILES.get("fixture")

    if not uploaded_file or not uploaded_file.name.lower().endswith(".json"):
        return HttpResponse("Please upload a JSON fixture.")

    if uploaded_file.size > 10 * 1024 * 1024:
        return HttpResponse("File is too large. Maximum size is 10 MB.")

    temp_path = None

    try:
        with tempfile.NamedTemporaryFile(
            mode="wb", suffix=".json", delete=False
        ) as temp_file:
            for chunk in uploaded_file.chunks():
                temp_file.write(chunk)
            temp_path = temp_file.name

        call_command("loaddata", temp_path, verbosity=0)

        return HttpResponse(
            "SUCCESS! Food Cravings data imported successfully."
        )

    except Exception:
        return HttpResponse(
            "Import failed. Please check the server logs.",
            status=500
        )

    finally:
        if temp_path and os.path.exists(temp_path):
            os.remove(temp_path)
