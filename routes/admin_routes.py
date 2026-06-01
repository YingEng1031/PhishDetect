from functools import wraps
from flask import (Blueprint, render_template, request,
                   redirect, url_for, session, jsonify)
from database.db import verify_admin, DetectionLog, Feedback, SystemStatistics

admin_bp = Blueprint("admin", __name__, url_prefix="/admin")


def login_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if not session.get("admin_logged_in"):
            return redirect(url_for("admin.login"))
        return f(*args, **kwargs)
    return decorated


@admin_bp.route("/login", methods=["GET", "POST"])
def login():
    error = None
    if request.method == "POST":
        admin_id = request.form.get("admin_id", "").strip()
        password = request.form.get("password", "")
        if verify_admin(admin_id, password):
            session["admin_logged_in"] = True
            session["admin_id"]        = admin_id
            return redirect(url_for("admin.dashboard"))
        error = "Invalid Admin ID or password."
    return render_template("admin_login.html", error=error)


@admin_bp.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("admin.login"))


@admin_bp.route("/dashboard")
@login_required
def dashboard():
    stats = SystemStatistics.get()
    return render_template("admin_dashboard.html",
                           stats=stats,
                           admin_id=session.get("admin_id"))


@admin_bp.route("/logs")
@login_required
def logs():
    label_filter = request.args.get("label", "All")
    rows         = DetectionLog.get_all(label_filter=label_filter)
    return render_template("detection_logs.html",
                           logs=rows,
                           label_filter=label_filter,
                           admin_id=session.get("admin_id"))


@admin_bp.route("/feedback-management")
@login_required
def feedback_management():
    status_filter = request.args.get("status", "All")
    type_filter   = request.args.get("type",   "All")
    rows          = Feedback.get_all(status_filter=status_filter, type_filter=type_filter)
    return render_template("feedback_management.html",
                           feedback_list=rows,
                           status_filter=status_filter,
                           type_filter=type_filter,
                           admin_id=session.get("admin_id"))


@admin_bp.route("/feedback/resolve/<int:feedback_id>", methods=["POST"])
@login_required
def resolve_feedback(feedback_id):
    data  = request.get_json(silent=True) or {}
    label = data.get("label", "")
    if label not in ("Phishing", "Legitimate"):
        return jsonify({"success": False, "error": "Invalid label"}), 400
    Feedback.resolve(feedback_id, label)
    return jsonify({"success": True})


@admin_bp.route("/feedback/reopen/<int:feedback_id>", methods=["POST"])
@login_required
def reopen_feedback(feedback_id):
    Feedback.reopen(feedback_id)
    return jsonify({"success": True})


@admin_bp.route("/logs/delete/<int:log_id>", methods=["POST"])
@login_required
def delete_log(log_id):
    DetectionLog.delete(log_id)
    return jsonify({"success": True})
