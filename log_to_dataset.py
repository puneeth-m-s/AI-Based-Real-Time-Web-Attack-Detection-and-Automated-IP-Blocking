import json

input_file = "/var/ossec/logs/alerts/alerts.json"
output_file = "/root/attack_dataset.csv"

with open(input_file, "r") as f, open(output_file, "a") as out:
    for line in f:
        try:
            alert = json.loads(line)

            log = alert.get("full_log", "")
            level = alert.get("rule", {}).get("level", 0)

            if log:
                log = log.replace("HTTP/1.1", "").strip()

                # label based on severity
                label = 1 if level >= 10 else 0

                out.write(f"{log},{label}\n")

        except:
            continue

print("Logs added to dataset.")
