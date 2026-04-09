#!/usr/bin/env python3
"""Parse CSV filenames from a folder and insert into tags.db. Re-runnable (INSERT OR IGNORE)."""

import re
import sqlite3
import sys
from pathlib import Path

PREFIX = "BMABWM.PLC.BW_"

SEQUENCE_KEYWORDS = [
    "PLANTSEQ", "PLANTAIRSEQ", "PLANTWATERSEQ", "PLANTYIELD",
    "FLOTSEQ", "FLOCSEQ", "CTSEQ", "PFSEQ",
    "CSRRECSEQ", "CSRFEEDSEQ",
    "CSRCOALCHGALMANG", "CSRCOALCHGENDANG", "CSRCOALCHGANG",
    "CSRCOALCHGTMSTR", "CSRCOALCHGTYPE", "CSRCOALCHG",
    "FILTDF1SEQ", "FILTDF2SEQ", "FILTDF",
    "Coal", "CHPPWSTNKLC",
    "CCM1SEQ", "CCM2SEQ", "FCM1SEQ", "FCM2SEQ", "MFM1SEQ", "MFM2SEQ",
    "M1DMCSEQ", "M2DMCSEQ",
]
# Sort longest-first so greedy match works
SEQUENCE_KEYWORDS.sort(key=len, reverse=True)

VALID_PLANT_AREAS = {"R", "C", "P", "T", "W", "D", "F", "L"}

PLANT_AREA_DESC = {
    "R": "ROM and Raw Coal Handling System",
    "C": "Coal Preparation Plant",
    "P": "Product Handling and Stacking",
    "T": "Product Reclaim and Train Loadout",
    "W": "Waste Disposal (Rejects and Tailings)",
}

EQUIP_TYPE_DESC = {
    ("R", "CR"): "ROM Crushers", ("R", "CV"): "ROM Conveyors", ("R", "BN"): "ROM Bins",
    ("R", "CS"): "ROM Coal Screens", ("R", "ST"): "Reclaimer",
    ("C", "PU"): "CPP Pumps", ("C", "CE"): "Centrifuges", ("C", "FC"): "Flotation Circuit",
    ("C", "FI"): "Flotation Instrumentation", ("C", "CO"): "CPP Conveyors",
    ("C", "FE"): "Feeder", ("C", "VP"): "Vacuum Pumps", ("C", "MS"): "Magnetic Separator",
    ("C", "FP"): "Filter Press", ("C", "MC"): "Medium Circuit (DMC)",
    ("C", "CY"): "Classifying Cyclones", ("C", "FA"): "Feed Agitators",
    ("C", "BX"): "Box (bypass valves)", ("C", "AR"): "Online Analysers",
    ("C", "BN"): "Bins/Hoppers", ("C", "CM"): "Circuit Mode",
    ("C", "DB"): "Distribution Board", ("C", "SU"): "Sizing Sumps",
    ("C", "SC"): "Sizing Screens", ("C", "SB"): "Sizing Bins",
    ("C", "SL"): "Sizing Sluice/Valves", ("C", "SA"): "Size Analysers",
    ("C", "TH"): "Thickeners", ("C", "TK"): "Tanks", ("C", "UP"): "Utility Pumps",
    ("P", "CV"): "Product Conveyors", ("P", "ST"): "Stacker",
    ("P", "MC"): "Power Main Circuit", ("P", "MG"): "Power Main Generator",
    ("D", "SU"): "Dust Suppression",
}

SIGNAL_DESC = {
    "PV": "Process Variable", "OP": "Output", "SP": "Setpoint", "CAS": "Cascade control mode",
    "sPV": "String Process Variable", "MV": "Manipulated Variable",
    "KP": "Proportional Gain", "TI": "Integral Gain", "TD": "Derivative Gain",
    "UR": "Upper Range", "LR": "Lower Range", "CA": "Cascade mode",
    "HH": "High-High Alarm setpoint", "H": "High Alarm setpoint",
    "L": "Low Alarm setpoint", "LL": "Low-Low Alarm setpoint",
    "HHA": "High-High Alarm status", "HA": "High Alarm status",
    "LA": "Low Alarm status", "LLA": "Low-Low Alarm status",
    "AU": "Automatic", "BC": "Blocked Chute", "BD": "Belt Drift",
    "BF": "Blocked Filter", "BR": "Belt Ripped Detector", "BY": "Bypass or Override",
    "C": "Command Output", "CB": "Circuit Breaker", "CL": "Closed",
    "ELR": "Earth Leakage Relay", "ES": "E/Stop", "ESR": "E/Stop Relay",
    "FC": "Fluid Coupling", "FL": "Fault", "FTR": "Fail to Run", "FTS": "Fail to Stop",
    "HR": "Hours", "IL": "Interlock", "IS": "Main Isolator", "LI": "Local Isolator",
    "LP": "Lamp/Indication", "MC": "Main Contactor", "MD": "Metal Detected",
    "PB": "Pushbutton", "PU": "Pulse", "PW": "Pull Wire Switch",
    "R": "Remote", "RT": "Reset", "RN": "Running", "SA": "Control Supply",
    "SE": "Speed", "SI": "Siren", "ST": "Start", "STP": "Stop",
    "SV": "Solenoid Valve", "THR": "Thermistor", "TOL": "Thermal Overload",
    "TU": "Take Up Tower Limit", "US": "Underspeed",
    # MPR sub-signals
    "GF": "Ground Fault", "CF": "Internal/Communications Fault", "MJ": "Motor Jammed",
    "MT": "Magnetic Fault", "PH": "Phase Balance Fault", "SC": "Short Circuit Fault",
    "SH": "Shunt Fault", "SD": "Start Duration", "TOL02": "Thermal Overload",
    "UL": "Under Load Fault",
    # VSD sub-signals
    "ASP": "At Setpoint", "COM": "Communications Fault", "EL": "Earth Leakage Fault",
    "HLY": "Healthy", "OC": "Over Current Fault", "OF": "Over Frequency Fault",
    "OT": "Drive Over Temperature", "OV": "DC Link Over Voltage",
    "MPL": "Motor Phase Loss", "MST": "Motor Stalled", "RN02": "VSD Running",
    "SC02": "Short Circuit Fault", "SPL": "Supply Phase Loss",
    "THR02": "Thermistor Fault", "TM": "Time", "TR02": "Trip", "UL02": "Under Load Fault",
    # APC-specific
    "FSP": "Feed Setpoint", "CPV": "Controlled Process Variable",
    "CLL": "Control Lower Limit", "CUL": "Control Upper Limit",
    "FCPV": "Filtered Controlled PV", "FPG": "Filter Process Gain",
    "FPV": "Feed Process Variable", "NCLL": "Normalised Control Lower Limit",
    "NCPV": "Normalised Controlled PV", "NCUL": "Normalised Control Upper Limit",
    "ENB": "Enable", "SEL": "Select",
    # Sequence
    "ABT": "Sequence Abort", "HLD": "Sequence Hold", "STA": "Sequence Status",
    "AL": "Sequence Alarm",
    # Field device
    "FS": "Flow Switch", "LS": "Limit Switch", "PS": "Pressure Switch",
    "TS": "Temperature Switch", "VS": "Vibration Switch", "ZS": "Position Switch",
    "PSA": "Sampler",
}

DEVICE_DESC_PATTERNS = [
    (r"^ME[1-4]$", "Motor {}"),
    (r"^C0[1-9]$", "Current channel {}"),
    (r"^ACB$", "Air Circuit Breaker"),
    (r"^MPR$", "Motor Protection Relay"),
    (r"^VSD$", "Variable Speed Drive"),
    (r"^SEQ$", "Sequence controller"),
    (r"^SH$", "Shuttle Head"),
    (r"^BRK$", "Brake"),
    (r"^MM\d+$", "Moisture Meter"),
    (r"^FSV\d+$", "Flow Switching Valve"),
    (r"^FCV\d+$", "Flow Control Valve"),
    (r"^SV\d+$", "Solenoid Valve"),
    (r"^SOV\d+$", "Solenoid Operated Valve"),
    (r"^SCV\d+$", "Sample Cut Valve"),
    (r"^PT\d+$", "Pressure Transmitter"),
    (r"^LT\d*$", "Level Transmitter"),
    (r"^DT\d+$", "Density Transmitter"),
    (r"^TT\d+$", "Temperature Transmitter"),
    (r"^WT\d+$", "Weight Transmitter"),
    (r"^PDT\d+$", "Pressure Differential Transmitter"),
    (r"^WC\d+$", "Weightometer / Conveyor scale"),
    (r"^TOT\d*$", "Totaliser"),
    (r"^FIT\d+.*$", "Flow Indicating Transmitter"),
    (r"^QI\d+$", "Quality Indicator"),
    (r"^QV\d+$", "Quality Variable"),
    (r"^KC\d+$", "Settling Time Controller"),
    (r"^YT\d+$", "Vibration Transmitter"),
    (r"^FC\d+$", "Flow Controller"),
    (r"^PC\d+$", "Pressure Controller"),
    (r"^LC\d+$", "Level Controller"),
    (r"^LCL\d+$", "Level Controller"),
    (r"^DC\d+$", "Density Controller"),
    (r"^AGT\d+$", "Agitator"),
    (r"^FAN\d+$", "Fan"),
    (r"^FDR\d+$", "Feeder"),
    (r"^FLT\d+$", "Filter element"),
    (r"^VIB\d+$", "Vibrator"),
    (r"^BC\d+$", "Blocked Chute"),
    (r"^BCS\d+$", "Blocked Chute Switch"),
    (r"^BD\d+$", "Belt Drift"),
    (r"^BR\d+$", "Belt Rip"),
    (r"^BRS\d+$", "Belt Rip Switch"),
    (r"^GP$", "Grease Pump"),
    (r"^GTE\d+$", "Gate"),
    (r"^LTRC\d+$", "Level Transmitter RC"),
]

STREAM_DESC = {
    "0": "Common", "1": "Raw coal — Product", "2": "Raw coal — Bypass",
    "3": "Product Stockpile stacking and CPP feed", "4": "Product conveyor out to product area",
    "5": "Bypass conveyor out to product area", "6": "Train loadout feed conveyor",
    "7": "CPP Rejects",
}

DIGITAL_SIGNALS = {"FL", "AU", "RN", "CL", "SEL", "ENB", "ST", "STP", "BC", "BD", "BR",
                   "ES", "PW", "CB", "IL", "IS", "LI", "MC", "MD", "LP", "SI", "SV",
                   "THR", "TOL", "US", "OP", "BY", "ELR", "ESR", "FTR", "FTS", "PB",
                   "RT", "SA", "SE", "TU", "R", "C", "HR"}


def get_device_desc(device):
    if not device:
        return None
    for pattern, desc in DEVICE_DESC_PATTERNS:
        if re.match(pattern, device):
            return desc
    return None


def get_stream(area_number):
    if not area_number or len(area_number) < 1:
        return None, None
    d = area_number[0]
    return d, STREAM_DESC.get(d)


def get_module(area_number):
    if not area_number:
        return None
    try:
        n = int(area_number)
    except ValueError:
        return None
    if n <= 10: return "Common"
    if n <= 99: return "Extended Common"
    if n <= 199: return "Module 1"
    if n <= 299: return "Module 2"
    if n <= 399: return "Product Stockpile"
    if n <= 499: return "Product Conveyor"
    if n <= 599: return "Secondary Product / Bypass"
    if n <= 699: return "Train Loadout"
    if n <= 799: return "CPP Rejects"
    return None


def split_signal_raw(signal_raw):
    """Split e.g. 'PV01' -> ('PV', '01'), 'sPV' -> ('sPV', None)."""
    # Handle sPV special case
    if signal_raw == "sPV":
        return "sPV", None
    m = re.match(r"^([A-Za-z]+?)(\d+)$", signal_raw)
    if m:
        return m.group(1), m.group(2)
    return signal_raw, None


def infer_unit(equip_type, device, signal_type, plant_area):
    if signal_type in DIGITAL_SIGNALS:
        return None
    if signal_type != "PV" and signal_type != "SP":
        return None
    if device:
        if re.match(r"C0[1-9]$", device):
            return "A"
        if device.startswith("DT"):
            return "SG"
        if device.startswith("FIT") or re.match(r"FC\d", device):
            return "m3/hr"
        if device.startswith("PT") or device.startswith("PDT"):
            return "kPa"
        if device.startswith("WT"):
            return "TPH"
        if device.startswith("TOT") or device.endswith("TOT"):
            if equip_type == "SU":
                return "m3"
            return "T"
        if device.startswith("TT"):
            return "°C"
        if device.startswith("LT"):
            return "%"
        if device.startswith("KC"):
            return "sec"
        if device.startswith("QI") or device.startswith("QV"):
            return "%"
        if device.startswith("YT"):
            return "%"
        if device.startswith("WC"):
            return "T"
    if equip_type == "SA":
        return "%"
    if equip_type == "BN" and plant_area == "R":
        return "Min"
    return None


def parse_tag(short_tag):
    """Returns dict of parsed fields or (None, reason) on failure."""
    # Rule 2a — APC
    if short_tag.startswith("APC_"):
        remainder = short_tag[4:]  # after APC_
        last_us = remainder.rfind("_")
        if last_us < 0:
            return None, "no_signal_split"
        controller = remainder[:last_us]
        signal_raw = remainder[last_us + 1:]
        signal_type, instance = split_signal_raw(signal_raw)
        return {
            "plant_area": "C", "plant_area_desc": PLANT_AREA_DESC.get("C"),
            "equip_type": "APC", "equip_type_desc": "Advanced Process Control",
            "area_number": None, "equipment_id": "APC_" + controller,
            "stream": None, "stream_desc": None, "module": None,
            "device": None, "device_desc": None,
            "signal_type": signal_type, "signal_desc": SIGNAL_DESC.get(signal_type),
            "instance": instance,
        }, None

    # Rule 2b — Sequence/Control keywords
    for kw in SEQUENCE_KEYWORDS:
        if short_tag.startswith(kw + "_") or short_tag == kw:
            remainder = short_tag[len(kw):]
            if remainder.startswith("_"):
                remainder = remainder[1:]
            if not remainder:
                return None, "no_signal_split"
            # For multi-segment remainder like M2_SEL01 or PV02, last segment is signal
            parts = remainder.split("_")
            signal_raw = parts[-1]
            extra = "_".join(parts[:-1]) if len(parts) > 1 else None
            signal_type, instance = split_signal_raw(signal_raw)
            eq_id = kw
            if extra:
                eq_id = kw + "_" + extra
            return {
                "plant_area": "C", "plant_area_desc": PLANT_AREA_DESC.get("C"),
                "equip_type": kw, "equip_type_desc": "Sequence/Control",
                "area_number": None, "equipment_id": eq_id,
                "stream": None, "stream_desc": None, "module": None,
                "device": None, "device_desc": None,
                "signal_type": signal_type, "signal_desc": SIGNAL_DESC.get(signal_type),
                "instance": instance,
            }, None

    # Rule 5 — Standard tags
    # 5a — plant area
    plant_area = short_tag[0]
    if plant_area not in VALID_PLANT_AREAS:
        return None, "unknown_plant_area"

    # 5b — equip_type: alpha chars after plant area, before digits
    m = re.match(r"^[A-Z]([A-Z]+)(\d{3})", short_tag)
    if not m:
        return None, "no_area_number"
    equip_type = m.group(1)
    area_number = m.group(2)

    # 5d — equipment_id
    equipment_id = plant_area + equip_type + area_number

    # 5e — remainder after equipment_id
    remainder = short_tag[len(equipment_id):]

    # Handle optional leading underscore
    if remainder.startswith("_"):
        remainder = remainder[1:]

    if not remainder:
        return None, "no_signal_split"

    # Signal is always the final _-delimited segment
    last_us = remainder.rfind("_")
    if last_us < 0:
        # No underscore — entire remainder is signal_raw, no device
        device = None
        signal_raw = remainder
    else:
        device_part = remainder[:last_us]
        signal_raw = remainder[last_us + 1:]
        # device_part may have underscores (e.g. MPR, VSD, BRK sub-devices)
        device = device_part.replace("_", "") if not "_" in device_part else device_part
        # Keep underscores for multi-part devices like VSD, BRK, SH
        device = device_part

    # 5f — split signal_raw
    signal_type, instance = split_signal_raw(signal_raw)

    stream, stream_desc = get_stream(area_number)
    module = get_module(area_number)
    device_desc = get_device_desc(device) if device else None
    unit_hint = infer_unit(equip_type, device, signal_type, plant_area)

    return {
        "plant_area": plant_area, "plant_area_desc": PLANT_AREA_DESC.get(plant_area),
        "equip_type": equip_type,
        "equip_type_desc": EQUIP_TYPE_DESC.get((plant_area, equip_type)),
        "area_number": area_number, "equipment_id": equipment_id,
        "stream": stream, "stream_desc": stream_desc, "module": module,
        "device": device, "device_desc": device_desc,
        "signal_type": signal_type, "signal_desc": SIGNAL_DESC.get(signal_type),
        "instance": instance, "unit_hint": unit_hint,
    }, None


def main():
    if len(sys.argv) < 2:
        print("Usage: python ingest_tags.py <folder_path>")
        sys.exit(1)

    folder = Path(sys.argv[1])
    if not folder.is_dir():
        print(f"Error: {folder} is not a directory")
        sys.exit(1)

    db_path = Path(__file__).resolve().parent.parent / "tags.db"
    if not db_path.exists():
        print(f"Error: {db_path} not found. Run create_tag_db.py first.")
        sys.exit(1)

    csvs = sorted(folder.glob("*.csv"))
    if not csvs:
        print(f"No CSV files found in {folder}")
        sys.exit(0)

    conn = sqlite3.connect(db_path)
    source_folder = str(folder)
    inserted = 0
    skipped = 0
    unclassified = 0

    for csv_file in csvs:
        tag_name = csv_file.stem  # filename without .csv
        csv_path = str(csv_file)

        # Rule 1 — strip prefix
        if not tag_name.startswith(PREFIX):
            cur = conn.execute(
                "INSERT OR IGNORE INTO unclassified (tag_name, short_tag, reason, csv_path, source_folder) VALUES (?,?,?,?,?)",
                (tag_name, tag_name, "no_prefix", csv_path, source_folder))
            if cur.rowcount:
                unclassified += 1
            else:
                skipped += 1
            continue

        short_tag = tag_name[len(PREFIX):]
        parsed, reason = parse_tag(short_tag)

        if parsed is None:
            cur = conn.execute(
                "INSERT OR IGNORE INTO unclassified (tag_name, short_tag, reason, csv_path, source_folder) VALUES (?,?,?,?,?)",
                (tag_name, short_tag, reason, csv_path, source_folder))
            if cur.rowcount:
                unclassified += 1
            else:
                skipped += 1
            continue

        # For APC/Sequence tags, unit_hint may not be set
        unit_hint = parsed.get("unit_hint")

        cur = conn.execute(
            """INSERT OR IGNORE INTO tags
               (tag_name, short_tag, plant_area, plant_area_desc, equip_type, equip_type_desc,
                area_number, equipment_id, stream, stream_desc, module, device, device_desc,
                signal_type, signal_desc, instance, unit_hint, csv_path, source_folder)
               VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
            (tag_name, short_tag, parsed["plant_area"], parsed["plant_area_desc"],
             parsed["equip_type"], parsed["equip_type_desc"], parsed["area_number"],
             parsed["equipment_id"], parsed["stream"], parsed["stream_desc"],
             parsed["module"], parsed["device"], parsed["device_desc"],
             parsed["signal_type"], parsed["signal_desc"], parsed["instance"],
             unit_hint, csv_path, source_folder))

        if cur.rowcount:
            inserted += 1
        else:
            skipped += 1

    conn.commit()
    conn.close()

    total = len(csvs)
    print(f"Folder: {folder}/")
    print(f"  Found: {total} CSVs")
    print(f"  Inserted: {inserted} tags")
    print(f"  Skipped (existing): {skipped}")
    print(f"  Unclassified: {unclassified}")


if __name__ == "__main__":
    main()
