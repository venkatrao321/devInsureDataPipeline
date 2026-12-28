
# src/audit_logger.py

import csv
import logging
import threading
from datetime import datetime
from pathlib import Path
from logging.handlers import RotatingFileHandler


PROJECT_ROOT = Path(__file__).resolve().parents[1]
LOG_DIR = PROJECT_ROOT / "logs"

LOG_DIR.mkdir(parents=True, exist_ok=True)

_lock = threading.Lock()


# --------------------------------------------------
# 1. APPLICATION LOGGER
# --------------------------------------------------

def get_logger(name="InsureDataPipeline"):

    logger = logging.getLogger(name)

    logger.setLevel(logging.INFO)

    # Prevent duplicate handlers
    if logger.handlers:
        return logger

    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(name)s | %(message)s"
    )

    # Rotating log file
    file_handler = RotatingFileHandler(
        LOG_DIR / "application.log",
        maxBytes=5 * 1024 * 1024,
        backupCount=5,
        encoding="utf-8"
    )

    file_handler.setFormatter(formatter)

    # Console logging
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)

    logger.propagate = False

    return logger


# --------------------------------------------------
# 2. CSV AUDIT LOGGER
# --------------------------------------------------

AUDIT_COLUMNS = [
    "timestamp",
    "run_id",
    "file_name",
    "status",
    "total_rows",
    "source_path",
    "destination_path",
    "duration_seconds",
    "error_message"
]


def _write_audit_log(log_type, **details):

    today = datetime.now().strftime("%Y%m%d")

    log_file = LOG_DIR / f"{log_type}_log_{today}.csv"

    record = {
        "timestamp": datetime.now().isoformat(timespec="seconds"),
        "run_id": details.get("run_id", ""),
        "file_name": details.get("file_name", ""),
        "status": details.get("status", ""),
        "total_rows": details.get("total_rows", 0),
        "source_path": details.get("source_path", ""),
        "destination_path": details.get("destination_path", ""),
        "duration_seconds": details.get("duration_seconds", 0),
        "error_message": details.get("error_message", "")
    }

    with _lock:

        file_exists = log_file.exists()

        with open(
            log_file,
            mode="a",
            newline="",
            encoding="utf-8"
        ) as file:

            writer = csv.DictWriter(
                file,
                fieldnames=AUDIT_COLUMNS
            )

            if not file_exists:
                writer.writeheader()

            writer.writerow(record)


# --------------------------------------------------
# 3. INGESTION AUDIT
# --------------------------------------------------

def log_ingestion(**details):

    _write_audit_log("ingestion", **details)


# --------------------------------------------------
# 4. PREPROCESSING AUDIT
# --------------------------------------------------

def log_preprocess(**details):

    _write_audit_log("preprocess", **details)


# --------------------------------------------------
# 5. RETENTION AUDIT
# --------------------------------------------------

def log_retention(**details):

    _write_audit_log("retention", **details)
