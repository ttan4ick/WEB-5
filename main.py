from flask import Flask, render_template, make_response, jsonify

from backend.data import db_session
from backend.data.models.users import User
from backend.data.models.jobs import Jobs
from backend.data.db_session import global_init
from backend.data.api import jobs_api
from backend.data.api import users_api

app = Flask(__name__)
app.config["SECRET_KEY"] = "yandexlyceum_secret_key"


@app.errorhandler(404)
def not_found(error):
    return make_response(jsonify({'error': 'Not found'}), 404)


@app.route("/")
def index():
    session = db_session.create_session()
    jobs = session.query(Jobs).all()
    users = session.query(User).all()
    names = {name.id: (name.surname, name.name) for name in users}
    return render_template("index.html", jobs=jobs, names=names)


if __name__ == "__main__":
    global_init("backend/db/mars_explorer.db")
    app.register_blueprint(jobs_api.blueprint)
    app.register_blueprint(users_api.blueprint)
    app.run(port=8080, host="127.0.0.1")