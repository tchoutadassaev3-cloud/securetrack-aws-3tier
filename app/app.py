import os
from flask import Flask, render_template, request, redirect, url_for, flash, abort
from config import config
from database import db
from models import Incident

def create_app():
    app = Flask(__name__)

    env = os.environ.get("FLASK_ENV", "development")
    app.config.from_object(config.get(env, config["default"]))

    db.init_app(app)

    with app.app_context():
        db.create_all()

    # ── Dashboard ──────────────────────────────────────────────────────────────
    @app.route("/")
    def dashboard():
        severity_filter = request.args.get("severity", "")
        status_filter = request.args.get("status", "")

        query = Incident.query

        if severity_filter and severity_filter in Incident.SEVERITY_CHOICES:
            query = query.filter_by(severity=severity_filter)
        if status_filter and status_filter in Incident.STATUS_CHOICES:
            query = query.filter_by(status=status_filter)

        incidents = query.order_by(Incident.created_at.desc()).all()

        counts = {
            "total": Incident.query.count(),
            "open": Incident.query.filter_by(status="Open").count(),
            "investigating": Incident.query.filter_by(status="Investigating").count(),
            "critical": Incident.query.filter_by(severity="Critical").count(),
        }

        return render_template(
            "dashboard.html",
            incidents=incidents,
            counts=counts,
            severity_filter=severity_filter,
            status_filter=status_filter,
            severity_choices=Incident.SEVERITY_CHOICES,
            status_choices=Incident.STATUS_CHOICES,
        )

    # ── Create ─────────────────────────────────────────────────────────────────
    @app.route("/incidents/new", methods=["GET", "POST"])
    def create_incident():
        if request.method == "POST":
            title = request.form.get("title", "").strip()
            description = request.form.get("description", "").strip()
            severity = request.form.get("severity", "")
            status = request.form.get("status", "")
            source = request.form.get("source", "")

            errors = []
            if not title:
                errors.append("Title is required.")
            if not description:
                errors.append("Description is required.")
            if severity not in Incident.SEVERITY_CHOICES:
                errors.append("Invalid severity value.")
            if status not in Incident.STATUS_CHOICES:
                errors.append("Invalid status value.")
            if source not in Incident.SOURCE_CHOICES:
                errors.append("Invalid source value.")

            if errors:
                for error in errors:
                    flash(error, "danger")
                return render_template(
                    "create.html",
                    severity_choices=Incident.SEVERITY_CHOICES,
                    status_choices=Incident.STATUS_CHOICES,
                    source_choices=Incident.SOURCE_CHOICES,
                    form_data=request.form,
                )

            incident = Incident(
                title=title,
                description=description,
                severity=severity,
                status=status,
                source=source,
            )
            db.session.add(incident)
            db.session.commit()
            flash("Incident created successfully.", "success")
            return redirect(url_for("incident_detail", incident_id=incident.id))

        return render_template(
            "create.html",
            severity_choices=Incident.SEVERITY_CHOICES,
            status_choices=Incident.STATUS_CHOICES,
            source_choices=Incident.SOURCE_CHOICES,
            form_data={},
        )

    # ── Detail ─────────────────────────────────────────────────────────────────
    @app.route("/incidents/<int:incident_id>")
    def incident_detail(incident_id):
        incident = Incident.query.get_or_404(incident_id)
        return render_template("detail.html", incident=incident)

    # ── Edit ───────────────────────────────────────────────────────────────────
    @app.route("/incidents/<int:incident_id>/edit", methods=["GET", "POST"])
    def edit_incident(incident_id):
        incident = Incident.query.get_or_404(incident_id)

        if request.method == "POST":
            title = request.form.get("title", "").strip()
            description = request.form.get("description", "").strip()
            severity = request.form.get("severity", "")
            status = request.form.get("status", "")
            source = request.form.get("source", "")

            errors = []
            if not title:
                errors.append("Title is required.")
            if not description:
                errors.append("Description is required.")
            if severity not in Incident.SEVERITY_CHOICES:
                errors.append("Invalid severity value.")
            if status not in Incident.STATUS_CHOICES:
                errors.append("Invalid status value.")
            if source not in Incident.SOURCE_CHOICES:
                errors.append("Invalid source value.")

            if errors:
                for error in errors:
                    flash(error, "danger")
                return render_template(
                    "edit.html",
                    incident=incident,
                    severity_choices=Incident.SEVERITY_CHOICES,
                    status_choices=Incident.STATUS_CHOICES,
                    source_choices=Incident.SOURCE_CHOICES,
                )

            incident.title = title
            incident.description = description
            incident.severity = severity
            incident.status = status
            incident.source = source
            db.session.commit()
            flash("Incident updated successfully.", "success")
            return redirect(url_for("incident_detail", incident_id=incident.id))

        return render_template(
            "edit.html",
            incident=incident,
            severity_choices=Incident.SEVERITY_CHOICES,
            status_choices=Incident.STATUS_CHOICES,
            source_choices=Incident.SOURCE_CHOICES,
        )

    # ── Delete ─────────────────────────────────────────────────────────────────
    @app.route("/incidents/<int:incident_id>/delete", methods=["POST"])
    def delete_incident(incident_id):
        incident = Incident.query.get_or_404(incident_id)
        db.session.delete(incident)
        db.session.commit()
        flash(f'Incident "{incident.title}" has been deleted.', "success")
        return redirect(url_for("dashboard"))

    return app


app = create_app()

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    debug = os.environ.get("FLASK_ENV", "development") == "development"
    app.run(host="0.0.0.0", port=port, debug=debug)
