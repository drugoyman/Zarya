GRANT CONNECT ON DATABASE skorozvon TO mts_voice_etl;
CREATE SCHEMA mts_voice AUTHORIZATION mts_voice_etl;
SET LOCAL ROLE mts_voice_etl;
REVOKE ALL ON SCHEMA mts_voice FROM PUBLIC;
CREATE TABLE mts_voice.runs (
 id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY, started_at timestamptz NOT NULL DEFAULT now(),
 finished_at timestamptz, window_start timestamptz NOT NULL, window_end timestamptz NOT NULL,
 status text NOT NULL CHECK (status IN ('running','complete','failed')), fetched integer, error text
);
CREATE TABLE mts_voice.calls (
 application text NOT NULL, call_id text NOT NULL, started_at timestamptz NOT NULL,
 ended_at timestamptz, source_number text, destination_number text, account text,
 direction text, status text, duration numeric, run_id bigint REFERENCES mts_voice.runs,
 PRIMARY KEY(application,call_id)
);
CREATE INDEX ON mts_voice.calls(started_at);
CREATE TABLE mts_voice.legs (
 application text NOT NULL, call_id text NOT NULL, leg_no integer NOT NULL,
 started_at timestamptz, ended_at timestamptz, status text, cause_code text, cause_text text,
 sip_code text, sip_reason text, talk_seconds numeric,
 PRIMARY KEY(application,call_id,leg_no),
 FOREIGN KEY(application,call_id) REFERENCES mts_voice.calls
);
CREATE VIEW mts_voice.call_report AS
 SELECT c.*, (SELECT max(l.talk_seconds) FROM mts_voice.legs l WHERE (l.application,l.call_id)=(c.application,c.call_id)) AS max_leg_talk_seconds,
 ARRAY(SELECT DISTINCT l.cause_code FROM mts_voice.legs l WHERE (l.application,l.call_id)=(c.application,c.call_id) AND l.cause_code IS NOT NULL ORDER BY 1) AS cause_codes
 FROM mts_voice.calls c;
CREATE VIEW mts_voice.daily AS
 SELECT (started_at AT TIME ZONE 'Europe/Moscow')::date AS day_msk,application,direction,status,count(*) AS calls,
 count(*) FILTER(WHERE max_leg_talk_seconds>0) AS with_talk
 FROM mts_voice.call_report GROUP BY 1,2,3,4;
