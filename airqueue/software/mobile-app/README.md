# Mobile client interface stub

Read-only client contract: GET `/v1/readings/{node_id}` returning `reading` (node_id, co2_ppm, temp_c, rh_pct, observed_at), `age_s`, and `stale`. Display UNKNOWN for missing/stale readings. Do not describe CO2 as health or pathogen risk. No app build is included.
