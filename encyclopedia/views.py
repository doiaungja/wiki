from django.shortcuts import render, redirect
import random
import markdown2
from . import util


def index(request):
    return render(request, "encyclopedia/index.html", {
        "entries": util.list_entries()
    })

def entry(request, title):
    entries = util.list_entries()

    matched_title = None
    for entry_title in entries:
        if entry_title.lower() == title.lower():
            matched_title = entry_title
            break

    if matched_title is None:
        return render(request, "encyclopedia/error.html", {
            "message": "The requested page was not found."
        })

    content = util.get_entry(matched_title)
    html_content = markdown2.markdown(content)

    return render(request, "encyclopedia/entry.html", {
        "title": matched_title,
        "content": html_content
    })
    

def search(request):
    query = request.GET.get("q", "")
    entries = util.list_entries()

    for entry_title in entries:
        if entry_title.lower() == query.lower():
            return redirect("entry", title=entry_title)

    results = []
    for entry_title in entries:
        if query.lower() in entry_title.lower():
            results.append(entry_title)

    return render(request, "encyclopedia/search.html", {
        "query": query,
        "results": results
    })

def create(request):
    if request.method == "POST":
        title = request.POST.get("title", "").strip()
        content = request.POST.get("content", "")

        entries = util.list_entries()

        for entry_title in entries:
            if entry_title.lower() == title.lower():
                return render(request, "encyclopedia/error.html", {
                    "message": "An encyclopedia entry with this title already exists."
                })

        util.save_entry(title, content)
        return redirect("entry", title=title)

    return render(request, "encyclopedia/create.html")

def edit(request, title):
    entries = util.list_entries()

    matched_title = None
    for entry_title in entries:
        if entry_title.lower() == title.lower():
            matched_title = entry_title
            break

    if matched_title is None:
        return render(request, "encyclopedia/error.html", {
            "message": "The requested page was not found."
        })

    if request.method == "POST":
        content = request.POST.get("content", "")
        util.save_entry(matched_title, content)
        return redirect("entry", title=matched_title)

    content = util.get_entry(matched_title)

    return render(request, "encyclopedia/edit.html", {
        "title": matched_title,
        "content": content
    })

def random_entry(request):
    entries = util.list_entries()
    title = random.choice(entries)

    return redirect("entry", title=title)