from dataclasses import dataclass, field
from datetime import datetime


@dataclass
class Email:
    body_text: str
    subject: str = ""
    submission_timestamp: str = field(
        default_factory=lambda: datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    )
