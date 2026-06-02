import os
from flask import Blueprint, render_template, request, jsonify
from model.predict import DetectionModel
from model.email import Email
from database.db import DetectionLog, Feedback

user_bp = Blueprint("user", __name__)

_local_model = os.path.join(os.path.dirname(__file__), "..", "model", "bert_phishing_model")
MODEL_PATH = os.environ.get(
    "BERT_MODEL_PATH",
    _local_model if os.path.isfile(os.path.join(_local_model, "model.safetensors")) else "YingEng1031/phishdetect-bert"
)

detection_model = DetectionModel(model_path=MODEL_PATH)


@user_bp.route("/", methods=["GET"])
def index():
    return render_template("index.html")


@user_bp.route("/analyse", methods=["POST"])
def analyse():
    data       = request.get_json(silent=True) or {}
    email_text = data.get("email_text", "").strip()

    if not email_text:
        return jsonify({"error": "Email content is required."}), 400
    if len(email_text) > 50000:
        return jsonify({"error": "Email content is too long (max 50,000 characters)."}), 400

    try:
        email  = Email(body_text=email_text)
        result = detection_model.predict(email.body_text)
        log_id = DetectionLog.save(
            result.label,
            result.confidence,
            result.latency_ms,
            email.body_text
        )
        result.log_id = log_id
        return jsonify(result.to_dict())
    except Exception as e:
        return jsonify({"error": f"Prediction failed: {str(e)}"}), 500


@user_bp.route("/feedback", methods=["GET"])
def feedback_page():
    log_id         = request.args.get("log_id", type=int)
    original_label = request.args.get("label", "Unknown")
    return render_template("feedback.html", log_id=log_id, original_label=original_label)


@user_bp.route("/feedback", methods=["POST"])
def submit_feedback():
    data                    = request.get_json(silent=True) or {}
    log_id                  = data.get("log_id")
    original_label          = data.get("original_label", "")
    reported_classification = data.get("reported_classification", "")
    user_comments           = data.get("user_comments", "")

    if not reported_classification:
        return jsonify({"error": "Please select a classification type."}), 400

    Feedback.save(log_id, original_label, reported_classification, user_comments)
    return jsonify({"success": True})


@user_bp.route("/result")
def result():
    return render_template("result.html")
