"""Store the authorized Exolve call history. No telephony configuration requests."""
import json
from datetime import datetime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

import psycopg
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

URL = "https://api.exolve.ru/statistics/call-history/v2/GetList"
MSK = ZoneInfo("Europe/Moscow")
LIMIT = 100
UPSERT = """INSERT INTO mts_voice.calls VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
 ON CONFLICT(application,call_id) DO UPDATE SET started_at=excluded.started_at,
 ended_at=excluded.ended_at,source_number=excluded.source_number,destination_number=excluded.destination_number,
 account=excluded.account,direction=excluded.direction,status=excluded.status,duration=excluded.duration,run_id=excluded.run_id"""


def fetch(session, start, end):
    offset = 0
    seen = set()
    while True:
        response = session.post(URL, json={"date_from": start.isoformat(), "date_to": end.isoformat(),
                                "offset": offset, "limit": LIMIT}, timeout=(10, 50))
        response.raise_for_status()
        data = response.json()
        rows = data["calls"]
        if not isinstance(rows, list) or len(rows) > LIMIT:
            raise ValueError("unexpected page")
        for r in rows:
            key = (r["application_uuid"], r["call_id"])
            if key in seen:
                raise ValueError("unstable pagination")
            seen.add(key)
            stamp = datetime.fromisoformat(r["start_time"].replace("Z", "+00:00"))
            if start <= stamp < end:
                yield r
        if len(rows) < LIMIT:
            break
        offset += LIMIT


def save(cur, r, run):
    key = (r["application_uuid"], r["call_id"])
    cur.execute(UPSERT, (*key, r["start_time"], r.get("end_time"), r.get("from"), r.get("to"),
                        r.get("account"), r.get("direction"), r["status"], r.get("duration"), run))
    cur.execute("DELETE FROM mts_voice.legs WHERE application=%s AND call_id=%s", key)
    for n, leg in enumerate(r["legs"]):
        cur.execute("INSERT INTO mts_voice.legs VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)",
                    (*key, n, leg.get("start_time"), leg.get("end_time"), leg.get("status"),
                     leg.get("cause_code"), leg.get("cause_text") or leg.get("cause_description"),
                     leg.get("sip_code"), leg.get("sip_reason"), leg.get("talk_time")))


def main():
    secrets = Path("/run/secrets")
    session = requests.Session()
    session.headers["Authorization"] = "Bearer " + (secrets/"token").read_text(encoding="utf-8-sig").strip()
    session.mount("https://", HTTPAdapter(max_retries=Retry(total=3, backoff_factor=1,
                  allowed_methods={"POST"}, status_forcelist=(429, 502, 503, 504))))
    with psycopg.connect(**json.loads((secrets/"db.json").read_text()), autocommit=True) as db:
        if not db.execute("SELECT pg_try_advisory_lock(192618005)").fetchone()[0]:
            return
        db.execute("UPDATE mts_voice.runs SET status='failed',finished_at=now(),error='interrupted' WHERE status='running'")
        last = db.execute("SELECT max(window_end) FROM mts_voice.runs WHERE status='complete'").fetchone()[0]
        end = datetime.now(timezone.utc).replace(microsecond=0)
        midnight = end.astimezone(MSK).replace(hour=0, minute=0, second=0, microsecond=0)
        start = min(last, midnight) - timedelta(days=1) if last else midnight - timedelta(days=1)
        run = db.execute("INSERT INTO mts_voice.runs(window_start,window_end,status) VALUES(%s,%s,'running') RETURNING id",
                         (start,end)).fetchone()[0]
        count = 0
        try:
            with db.transaction(), db.cursor() as cur:
                cursor = start
                while cursor < end:
                    stop = min(cursor + timedelta(hours=1), end)
                    for r in fetch(session, cursor, stop):
                        save(cur, r, run)
                        count += 1
                    cursor = stop
                cur.execute("UPDATE mts_voice.runs SET status='complete',finished_at=now(),fetched=%s WHERE id=%s", (count,run))
        except Exception as exc:
            detail = type(exc).__name__
            if isinstance(exc, requests.HTTPError):
                detail += " HTTP " + str(exc.response.status_code)
            db.execute("UPDATE mts_voice.runs SET status='failed',finished_at=now(),error=%s WHERE id=%s", (detail,run))
            raise SystemExit(detail) from None
        print(f"run={run} fetched={count} through={end.isoformat()}", flush=True)


if __name__ == "__main__":
    main()
