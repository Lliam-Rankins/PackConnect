# Chat delivery latency: polling vs Supabase Realtime

How long a message takes to reach the recipient with the inherited 3-second
polling, compared with a Supabase Broadcast signal followed by a refetch.

## Results (Nov 30, 2026)

60 messages per method, none missed. Raw samples are in
[`chat_latency_results.json`](chat_latency_results.json).

| Measure | 3 s polling | Realtime |
| --- | --- | --- |
| Median | 1.89 s | 1.00 s |
| Mean | 1.90 s | 1.02 s |
| 95th percentile | 3.41 s | 1.11 s |
| Fastest | 0.58 s | 0.91 s |
| Slowest | 3.72 s | 2.13 s |
| Chat fetches per minute while messages arrive | 17.9 | 11.4 |
| Chat fetches per minute when idle | 17.5 | 2.0 |

The median is 47% lower with Realtime, the 95th percentile is 3.1 times faster,
and an idle chat makes 89% fewer fetches. The active fetch rate depends on how
often messages are sent.

## Method

- Latency runs from the start of the send request until the recipient's client
  has fetched the message.
- A local Flask server uses the database and Realtime project configured in
  `backend/.env` (hosted Supabase for the results above).
- `chat_latency_client.mjs` copies the load loop in
  `frontend/src/Messaging.jsx`: polling waits 3 s after each fetch; Realtime
  refetches on each signal and also polls every 30 s. Update the script if that
  loop changes.
- Each method has its own conversation, and both run at the same time. Messages
  are sent after a random gap of 1 to 7 s.
- The idle fetch rate is counted over two minutes with no messages.
- Both methods use the current backend, so the difference is the delivery method
  alone.

## Limitations

- One run, from one machine and network. Times depend on the distance to the
  database and Realtime servers.
- No browser is involved, so rendering time is excluded.
- Only the open chat's fetches are counted, not notification polling.

## Reproduce

You need the backend requirements, `npm install` in `frontend`, and
`SUPABASE_DB_URL`, `SUPABASE_URL`, `SUPABASE_SECRET_KEY` and a publishable or anon
key in `backend/.env`. A run takes about eight minutes. From the repository root:

```sh
.venv/bin/python eval/chat_latency.py --allow-hosted
```

The script creates a `bench_…` schema, applies the migrations to it with fictional
students, and drops it at the end. It skips the migration that edits the live
Realtime publication, removes the foreign keys to `auth.users`, and uses a random
`FLASK_SECRET_KEY` so its signals cannot reach real students' channels. If a run
is killed before cleanup, drop the leftover `bench_…` schema by hand. It
overwrites the results file; use `--out` to keep the previous one.
