import math


def check_figures(value):
    try:
        num = float(value)
        if math.isnan(num):
            return False
        return True
    except (TypeError, ValueError):
        return False


def pick_gscale(kp_index):
    if not check_figures(kp_index):
        return "UNKNOWN"

    kp = float(kp_index)

    if kp >= 9.0:
        return "5"
    elif kp >= 8.0:
        return "4"
    elif kp >= 7.0:
        return "3"
    elif kp >= 6.0:
        return "2"
    elif kp >= 5.0:
        return "1"
    else:
        return "0"


def pick_flareclass(xray_flux):
    if not check_figures(xray_flux):
        return "UNKNOWN"

    flux = float(xray_flux)

    if flux <= 0:
        return "UNKNOWN"

    if flux >= 1e-4:
        klass = "X"
        base = 1e-4
    elif flux >= 1e-5:
        klass = "M"
        base = 1e-5
    elif flux >= 1e-6:
        klass = "C"
        base = 1e-6
    elif flux >= 1e-7:
        klass = "B"
        base = 1e-7
    else:
        klass = "A"
        base = 1e-8

    strength = flux / base
    label = klass + str(round(strength, 1))
    return klass, label


def pick_rscale(xray_flux):
    if not check_figures(xray_flux):
        return "UNKNOWN"

    flux = float(xray_flux)

    if flux >= 2e-3:
        return "5"
    elif flux >= 1e-3:
        return "4"
    elif flux >= 1e-4:
        return "3"
    elif flux >= 5e-5:
        return "2"
    elif flux >= 1e-5:
        return "1"
    else:
        return "0"


def cultivate_data(raw_data):
    kp = raw_data.get("kp_index", float("nan"))
    xray = raw_data.get("xray_flux", float("nan"))
    bz = raw_data.get("imf_bz", float("nan"))
    g_scale = pick_gscale(kp)
    flare_class , flare_label = pick_flareclass(xray)
    r_scale = pick_rscale(xray)

    result = {
        "kp_index": kp,
        "xray_flux": xray,
        "imf_bz": bz,
        "g_scale": g_scale,
        "r_scale": r_scale,
        "flare_class": flare_class,
        "flare_label": flare_label,
    }
    return result