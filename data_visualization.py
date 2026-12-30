import matplotlib.pyplot as plt
import pandas as pd

telemetry_data = pd.read_csv("telemetry_log.csv")

# graph of kp_index and imf_bz over time

timestamps = pd.to_datetime(telemetry_data["timestamp_utc"], errors="coerce")
kp_values = pd.to_numeric(telemetry_data["kp_index"], errors="coerce")
imf_bz = pd.to_numeric(telemetry_data["imf_bz"], errors="coerce")
plt.figure(figsize=(12, 4), dpi=150, facecolor="aliceblue", edgecolor="black")
plt.plot(timestamps, kp_values, marker="o", markersize=3)
plt.plot(timestamps, imf_bz, marker="x", markersize=3, color="orange")
plt.title("Kp Index and IMF Bz Over Time")
plt.xlabel("Timestamp (UTC)")
plt.ylabel("Kp Index and IMF Bz")
plt.legend(["Kp Index", "IMF Bz"])

step = max(1, len(timestamps) // 10)
plt.xticks(timestamps.iloc[::step], rotation=45, ha="right")
plt.tight_layout()
plt.savefig("kp_imf_bz_over_time.png", dpi=150)
plt.show()


# graph of r_scale and g_scale over time

r_scale = pd.to_numeric(telemetry_data["r_scale"], errors="coerce")
g_scale = pd.to_numeric(telemetry_data["g_scale"], errors="coerce")
plt.figure(figsize=(12, 4), dpi=150, facecolor="aliceblue", edgecolor="black")
plt.plot(timestamps, g_scale, marker="o", markersize=3)
plt.plot(timestamps, r_scale, marker="x", markersize=3, color="orange")
plt.title("G Scale and R Scale Over Time")
plt.xlabel("Timestamp (UTC)")
plt.ylabel("G Scale and R Scale")
plt.legend(["G Scale", "R Scale"])

step = max(1, len(timestamps) // 10)
plt.xticks(timestamps.iloc[::step], rotation=45, ha="right")
plt.tight_layout()
plt.savefig("g_r_scale_over_time.png", dpi=150)
plt.show()


# graph of xray_flux over time 

xray_flux = pd.to_numeric(telemetry_data["xray_flux"], errors="coerce")
plt.figure(figsize=(12, 4), dpi=150, facecolor="aliceblue", edgecolor="black")
plt.plot(timestamps, xray_flux , marker="o", markersize=3)
plt.title("X-ray Flux Over Time")
plt.xlabel("Timestamp (UTC)")
plt.ylabel("X-ray Flux")
plt.tight_layout()
plt.legend(["X-ray Flux"])

step = max(1, len(timestamps) // 10)
plt.xticks(timestamps.iloc[::step], rotation=45, ha="right")
plt.tight_layout()
plt.savefig("xray_flux_over_time.png", dpi=150)
plt.show()


# graph of flare_label

plt.figure(figsize=(12, 4), dpi=150, facecolor="aliceblue", edgecolor="black")
plt.plot(timestamps, telemetry_data.flare_label, marker="o", markersize=3)
plt.title("ionospheric disturbance Over Time")
plt.xlabel("Timestamp (UTC)")
plt.ylabel("flare label")
plt.tight_layout()
plt.legend(["flare label"])

step = max(1, len(timestamps) // 10)
plt.xticks(timestamps.iloc[::step], rotation=45, ha="right")
plt.tight_layout()
plt.savefig("flare_label_over_time.png", dpi=150)
plt.show()








