#gcp-bucket-monitoring/
#│
#├── GCPBucketMonitor.py
#├── requirements.txt
#├── README.md
#├── config.yaml
#└── logs/
#    └── bucket_monitor.log




from google.cloud import storage
from datetime import datetime, timedelta, timezone
import logging
import sys

# Configuration
BUCKET_NAME = "DailyRun"
RETENTION_DAYS = 30

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s"
)


def scan_bucket():

    client = storage.Client()
    bucket = client.bucket(BUCKET_NAME)

    cutoff_date = datetime.now(timezone.utc) - timedelta(
        days=RETENTION_DAYS
    )

    folder_details = {}

    logging.info(f"Scanning bucket: {BUCKET_NAME}")

    blobs = client.list_blobs(bucket)

    for blob in blobs:

        # Identify first-level folder
        if "/" not in blob.name:
            continue

        folder_name = blob.name.split("/")[0]

        if folder_name not in folder_details:
            folder_details[folder_name] = {
                "latest_modified": blob.updated,
                "object_count": 0
            }

        folder_details[folder_name]["object_count"] += 1

        if blob.updated > folder_details[folder_name]["latest_modified"]:
            folder_details[folder_name]["latest_modified"] = blob.updated

    stale_folders = []

    for folder, details in folder_details.items():

        latest_modified = details["latest_modified"]

        if latest_modified < cutoff_date:

            stale_folders.append(folder)

            age_days = (
                datetime.now(timezone.utc) - latest_modified
            ).days

            logging.warning(
                f"STALE FOLDER: {folder}/ | "
                f"Last Modified: {latest_modified} | "
                f"Age: {age_days} days | "
                f"Objects: {details['object_count']}"
            )

    if stale_folders:

        logging.warning(
            f"ALERT: Found {len(stale_folders)} "
            f"folders older than {RETENTION_DAYS} days."
        )

        return False

    logging.info("No stale folders detected.")
    return True


if __name__ == "__main__":

    try:
        healthy = scan_bucket()

        if not healthy:
            sys.exit(1)

    except Exception as error:
        logging.exception(f"Bucket monitoring failed: {error}")
        sys.exit(2)
