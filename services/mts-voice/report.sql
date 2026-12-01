-- psql -v day=YYYY-MM-DD -f report.sql
BEGIN READ ONLY;
SET LOCAL TIME ZONE 'Europe/Moscow';
SELECT status,window_start,window_end,finished_at,fetched,error
FROM mts_voice.runs ORDER BY id DESC LIMIT 3;

SELECT day_msk,application,direction,status,calls,with_talk
FROM mts_voice.daily WHERE day_msk=:'day'::date ORDER BY application,direction,status;

-- One row per unsuccessful call. Codes on separate legs are grouped.
SELECT started_at,call_id,source_number,direction,status,cause_codes
FROM mts_voice.call_report
WHERE started_at >= :'day'::date AND started_at < :'day'::date + 1
  AND (status IN ('failed','rejected') OR EXISTS (
    SELECT 1 FROM mts_voice.legs l WHERE (l.application,l.call_id)=(call_report.application,call_report.call_id)
    AND (l.status IN ('failed','rejected') OR l.sip_code ~ '^[456][0-9][0-9]$')))
ORDER BY started_at,call_id;
COMMIT;
