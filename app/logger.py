import csv
import os
from datetime import datetime

FILE_NAME = "data/results.csv"


def save_result(participant, scenario, decision, confidence, decision_time, accuracy):

    os.makedirs("data", exist_ok=True)

    file_exists = os.path.isfile(FILE_NAME)

    with open(FILE_NAME, "a", newline="", encoding="utf-8") as file:

        writer = csv.writer(file)

        if not file_exists:
            writer.writerow([
                "Timestamp",
                "Participant",
                "Scenario",
                "Decision",
                "Confidence",
                "Decision Time (Seconds)",
                "Accuracy"
            ])

        writer.writerow([
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            participant,
            scenario,
            decision,
            confidence,
            decision_time,
            accuracy
        ])