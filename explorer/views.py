"""
Views for the dependency explorer app.
"""

import json

from django.conf import settings
from django.http import Http404, JsonResponse
from django.shortcuts import render

from . import services


def home(request):
    """Homepage with search bar and dependency grid."""
    deps = services.get_all_deps()
    context = {
        "app_name": settings.APP_NAME,
        "ecosystem": settings.ECOSYSTEM,
        "framework": settings.FRAMEWORK,
        "deps": deps,
        "deps_json": json.dumps(deps),
        "dep_count": len(deps),
    }
    return render(request, "home.html", context)


def dep_detail(request, name, version):
    """Detail page for a single dependency."""
    dep = services.find_dep(name, version)
    if dep is None:
        raise Http404(f"Dependency {name}@{version} not found")
    sonatype_url = services.get_sonatype_url(dep["purl"])
    context = {
        "app_name": settings.APP_NAME,
        "ecosystem": settings.ECOSYSTEM,
        "framework": settings.FRAMEWORK,
        "dep": dep,
        "sonatype_url": sonatype_url,
        "page_title": f"{dep['name']} {dep['version']}",
    }
    return render(request, "dep_detail.html", context)


def info(request):
    """JSON endpoint returning app metadata."""
    deps = services.get_all_deps()
    return JsonResponse(
        {
            "name": settings.APP_NAME,
            "ecosystem": settings.ECOSYSTEM,
            "framework": settings.FRAMEWORK,
            "depCount": len(deps),
            "port": settings.LOCAL_PORT,
        }
    )


def health(request):
    """Health check endpoint."""
    return JsonResponse({"status": "UP"})


def search_api(request):
    """JSON search API for dependencies."""
    q = request.GET.get("q", "")
    results = services.search_deps(q)
    return JsonResponse(results, safe=False)
