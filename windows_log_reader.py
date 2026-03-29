import win32evtlog

EVENT_MAP = {
    4624: ("Successful Login", 3),
    4625: ("Failed Login", 10),
    4672: ("Admin Privileges Assigned", 15),
}

last_seen_record = 0

def get_latest_events(limit=5):
    global last_seen_record

    handle = win32evtlog.OpenEventLog("localhost", "Security")
    flags = win32evtlog.EVENTLOG_BACKWARDS_READ | win32evtlog.EVENTLOG_SEQUENTIAL_READ
    events = win32evtlog.ReadEventLog(handle, flags, 0)

    results = []

    for ev in events:
        if ev.RecordNumber <= last_seen_record:
            continue

        eid = ev.EventID & 0xFFFF
        if eid not in EVENT_MAP:
            continue

        activity, risk = EVENT_MAP[eid]

        results.append({
            "time": ev.TimeGenerated.strftime("%Y-%m-%d %H:%M:%S"),
            "event_id": eid,
            "activity": activity,
            "risk": risk
        })

        last_seen_record = max(last_seen_record, ev.RecordNumber)

        if len(results) >= limit:
            break

    return results
