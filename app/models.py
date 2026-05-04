from datetime import datetime
from database import db


class Incident(db.Model):
    __tablename__ = "incidents"

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(255), nullable=False)
    description = db.Column(db.Text, nullable=False)
    severity = db.Column(db.String(50), nullable=False)
    status = db.Column(db.String(50), nullable=False)
    source = db.Column(db.String(100), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)

    SEVERITY_CHOICES = ["Low", "Medium", "High", "Critical"]
    STATUS_CHOICES = ["Open", "Investigating", "Resolved", "Closed"]
    SOURCE_CHOICES = ["Manual", "GuardDuty", "Security Hub", "CloudWatch", "WAF", "Other"]

    def __repr__(self):
        return f"<Incident {self.id}: {self.title}>"

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "severity": self.severity,
            "status": self.status,
            "source": self.source,
            "created_at": self.created_at.isoformat(),
        }
