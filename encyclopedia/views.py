from django.shortcuts import render, redirect
import markdown2
import random

from . import util


def index(request):
    return render(request, "encyclopedia/index.html", {
        "entries": util.list_entries()
    })


def entry(request, title):
    entry = util.get_entry(title)

    if entry is None:
        return render(request, "encyclopedia/error.html", {
            "message": "The requested page does not exist."
        })

    return render(request, "encyclopedia/entry.html", {
        "title": title,
        "entry": markdown2.markdown(entry)
    })


def search(request):
    query = request.GET.get("q", "").strip()

    if query:
        entries = util.list_entries()

        for entry in entries:
            if entry.lower() == query.lower():
                return redirect("entry", title=entry)

        results = [
            entry for entry in entries
            if query.lower() in entry.lower()
        ]

        return render(request, "encyclopedia/search.html", {
            "entries": results,
            "query": query
        })

    return render(request, "encyclopedia/search.html", {
        "entries": [],
        "query": query
    })

def new_page(request):

    if request.method == "POST":

        title = request.POST["title"]
        content = request.POST["content"]

        if util.get_entry(title):
            return render(request, "encyclopedia/error.html", {
                "message": "An entry with this title already exists."
            })

        util.save_entry(title, content)

        return redirect("entry", title=title)

    return render(request, "encyclopedia/new_page.html")

def edit_page(request, title):

    entry = util.get_entry(title)

    if request.method == "POST":

        content = request.POST["content"]

        util.save_entry(title, content)

        return redirect("entry", title=title)

    return render(request, "encyclopedia/edit_page.html", {
        "title": title,
        "content": entry
    })

def random_page(request):

    entries = util.list_entries()

    title = random.choice(entries)

    return redirect("entry", title=title)