import csv
import json
import os
import time
from datetime import datetime, timezone

from config import INTERVAL_SEC
from noaa_fetcher import fetch_space_weather as space_weather_data
from aurora_alert_scale import cultivate_data 

csv1 = "telemetry_log.csv"
jsonl = "telemetry_log.jsonl"


def utc_time():
   epoch = datetime.now(timezone.utc)
   return epoch.strftime("%Y-%m-%d %H:%M:%S")


def save_csv(row):
    need_header = not os.path.exists(csv1)

    f = open(csv1, "a", newline="", encoding="utf-8")
    writer = csv.writer(f)

    if need_header:
        writer.writerow([
            "timestamp_utc",
            "kp_index",
            "xray_flux",
            "imf_bz",
            "g_scale",
            "r_scale",
            "flare_class",
            "flare_label",
        ])

    writer.writerow(row)
    f.close()


def jsonl_entry(entry):
    f = open(jsonl, "a", encoding="utf-8")
    line = json.dumps(entry)
    f.write(line + "\n")
    f.close()


def main():
    timestamp = utc_time()
    print("[" + timestamp + " UTC] let's get started")

    previous_reading = None

    while True:
        try:
            raw = space_weather_data()
            scales = cultivate_data(raw)
            timestamp = utc_time()

            kp = scales["kp_index"]
            xray = scales["xray_flux"]
            bz = scales["imf_bz"]
            g_scale = scales["g_scale"]
            r_scale = scales["r_scale"]
            flare_class = scales["flare_class"]
            flare_label = scales["flare_label"]

            

            entry = {
                "timestamp_utc": timestamp,
                "kp_index": kp,
                "xray_flux": xray,
                "imf_bz": bz,
                "g_scale": g_scale,
                "r_scale": r_scale,
                "flare_class": flare_class,
                "flare_label": flare_label,
            }

            row = [
                timestamp,
                kp,
                xray,
                bz,
                g_scale,
                r_scale,
                flare_class,
                flare_label,
            ]

            save_csv(row)
            jsonl_entry(entry)

            print(
                "[" + timestamp + " UTC] "
                + "Kp: " + str(kp) + " (" + g_scale + ") | "
                + "Flare: " + str(flare_label) + " (" + r_scale + ") | "
                + "Bz: " + str(bz) + " nT | " + "xray_flux: " + str(xray)
            )

            time.sleep(INTERVAL_SEC)

        except KeyboardInterrupt:
            stop_time = utc_time()
            print("\n[" + stop_time + " UTC] killed by user.")
            break
        except Exception as err:
            err_time = utc_time()
            print("[" + err_time + " UTC] Error:", err)
            time.sleep(10)


if __name__ == "__main__":
    main()