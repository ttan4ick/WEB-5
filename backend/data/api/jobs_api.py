import flask
from flask import jsonify, Blueprint, make_response, request

from backend.data import db_session
from backend.data.models.jobs import Jobs

blueprint = Blueprint("jobs_api", __name__, template_folder="templates")


@blueprint.errorhandler(404)
def not_found(error):
    return make_response(jsonify({'error': 'Not found'}), 404)


@blueprint.errorhandler(Exception)
def handle_exception(e):
    return jsonify({'error': str(e)}), 500


@blueprint.route("/api/jobs")
def get_jobs():
    db_sess = db_session.create_session()
    jobs = db_sess.query(Jobs).all()
    return flask.jsonify(
        {
            "jobs": [
                {
                    "id": item.id,
                    "job": item.job,
                    "team_leader": item.team_leader,
                    "work_size": item.work_size,
                    "collaborators": item.collaborators,
                    "start_date": item.start_date,
                    "end_date": item.end_date,
                    "is_finished": item.is_finished,
                }
                for item in jobs
            ]
        }
    )


@blueprint.route("/api/jobs/<int:job_id>", methods=["GET"])
def get_one_job(job_id):
    db_sess = db_session.create_session()
    jobs = db_sess.get(Jobs, job_id)
    if not jobs:
        return make_response(jsonify({"error": "Not found"}), 404)
    return flask.jsonify(
        {
            "jobs": {
                "id": jobs.id,
                "job": jobs.job,
                "team_leader": jobs.team_leader,
                "work_size": jobs.work_size,
                "collaborators": jobs.collaborators,
                "start_date": jobs.start_date,
                "end_date": jobs.end_date,
                "is_finished": jobs.is_finished,
            }
        }
    )


@blueprint.route("/api/jobs", methods=["POST"])
def create_job():
    if not request.json:
        return make_response(jsonify({"error": "Empty request"}), 400)
    elif not all(
        key in request.json
        for key in ["job", "team_leader", "work_size", "collaborators"]
    ):
        return make_response(jsonify({"error": "Bad request"}), 400)

    db_sess = db_session.create_session()
    job = Jobs(
        job=request.json["job"],
        team_leader=request.json["team_leader"],
        work_size=request.json["work_size"],
        collaborators=request.json["collaborators"],
        is_finished=request.json["is_finished"],
    )
    db_sess.add(job)
    db_sess.commit()
    return jsonify({"id": job.id})


@blueprint.route("/api/jobs/<int:job_id>", methods=["DELETE"])
def delete_job(job_id):
    db_sess = db_session.create_session()
    job = db_sess.get(Jobs, job_id)
    if not job:
        return make_response(jsonify({"error": "Bad request"}), 404)
    db_sess.delete(job)
    db_sess.commit()
    return make_response(jsonify({"success": f"Job {job_id} deleted"}), 200)


@blueprint.route("/api/jobs/<int:job_id>", methods=["POST"])
def editing_job(job_id):

    db_sess = db_session.create_session()
    job = db_sess.get(Jobs, job_id)

    if "job" in request.json:
        job.job = request.json["job"]
    if "team_leader" in request.json:
        job.team_leader = request.json["team_leader"]
    if "work_size" in request.json:
        job.work_size = request.json["work_size"]
    if "collaborators" in request.json:
        job.collaborators = request.json["collaborators"]
    if "is_finished" in request.json:
        job.is_finished = request.json["is_finished"]
    db_sess.commit()
    return jsonify({"id": job.id})