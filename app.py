import logging
import os

from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)
tasks = []

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
log = logging.getLogger("todo")


@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        if title:
            tasks.append({"title": title, "done": False})
            log.info("Task added: %s (total=%d)", title, len(tasks))
        return redirect(url_for("home"))
    return render_template("index.html", tasks=tasks)


@app.route("/done/<int:task_id>")
def done(task_id):
    if 0 <= task_id < len(tasks):
        tasks[task_id]["done"] = True
        log.info("Task done: id=%d", task_id)
    return redirect(url_for("home"))


@app.route("/delete/<int:task_id>")
def delete(task_id):
    if 0 <= task_id < len(tasks):
        removed = tasks.pop(task_id)
        log.info("Task deleted: %s", removed["title"])
    return redirect(url_for("home"))


@app.route("/health")
def health():
    return {"status": "ok", "tasks": len(tasks)}


@app.errorhandler(404)
def not_found(error):
    log.warning("404 Not Found: %s", request.path)
    return render_template("404.html", path=request.path), 404


if __name__ == "__main__":
    # debug тек жергілікті әзірлеуде: FLASK_DEBUG=1 болғанда ғана қосылады
    debug_mode = os.environ.get("FLASK_DEBUG", "0") == "1"
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=debug_mode)
