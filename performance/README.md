# Performance tests: restful-booker API

A JMeter framework for https://restful-booker.herokuapp.com, a public API made for testing practice. It runs 10 users at most. Please keep it that way, because the site is shared.

## Setup

1. Install Java (built with version 21).
2. Install [Apache JMeter 5.6.3](https://jmeter.apache.org/download_jmeter.cgi) and add its `bin` folder to `PATH`.

## Run

On Windows, from the `performance` folder:

| Command | What it does |
| --- | --- |
| `powershell -ExecutionPolicy Bypass -File .\run.ps1 smoke` | 2 users, 1 loop. Checks that the plan works |
| `powershell -ExecutionPolicy Bypass -File .\run.ps1 load` | 10 users, about 1 minute |

Settings can be changed for one run, for example `run.ps1 load -Jbrowse_loops=5` or `run.ps1 load -P95LimitMs 1000`.

On macOS or Linux, call JMeter directly. The `results/run1` folder must not exist yet, and the pass/fail check in `run.ps1` is not included:

```
jmeter -n -t restful-booker.jmx -q config/load.properties -l results/run1/results.jtl -e -o results/run1/report
```

To view or edit the plan, open `restful-booker.jmx` in the JMeter app.

**The site resets its data every 10 minutes.** If that happens during a run, bookings and logins disappear and many requests fail with 403 or 404. Run the test again.

## Reports

Each run gets its own folder, `results/<date-time>-<profile>/`. Open `report/index.html` there for the charts. The script also prints a summary table. It exits with code 1 if any request fails or a user request is too slow, so it can be used in CI.

## What the test does

| Group | Users | Loops | Steps |
| --- | --- | --- | --- |
| Setup | 1 | 1 | Health check, log in, create one shared booking |
| Browse bookings | 6 | 10 | List bookings, open the shared booking |
| Manage bookings | 4 | 5 | Log in once, then create, update, read, delete, confirm it is gone |
| Teardown | 1 | 1 | Delete the shared booking |

The two middle groups run at the same time. Setup and teardown run before and after them.

## Structure

```
restful-booker.jmx         Test plan
config/smoke.properties    Settings for the quick check
config/load.properties     Settings for the 10-user run
data/bookings.csv          20 bookings, one per "Manage bookings" loop
run.ps1                    Runs the test, builds the report, checks the result
results/                   Output, not committed
```

## Checks

- **Status code:** checked on every request.
- **Content:** login, create, update, read and list also check the response. This matters because the API answers a wrong password with status 200.
- **Response time:** the 95th percentile of each user request must be 1500 ms or less. This limit was set before the first run.

## Design decisions

- **Two user groups:** most people on a booking site look, and fewer make changes.
- **Shared booking:** other people use this API too. Browsing a booking created by the test avoids failures when someone deletes a random one.
- **Failed requests:** the user skips to the next loop, because later steps need the booking. If setup fails, the test stops.
- **`run.ps1`:** JMeter exits with 0 even when requests fail, so the script reads the result from the report.

## Results

10-user run on 23 December 2026: **228 requests, 0 failed, passed.** It took about 1 minute at 3.8 requests per second.

| Request | Count | Average ms | 95th percentile ms | Max ms |
| --- | --- | --- | --- | --- |
| Browse - List bookings | 60 | 368 | 931 | 935 |
| Browse - Open booking | 60 | 309 | 310 | 511 |
| Manage - Log in | 4 | 920 | 934 | 934 |
| Manage - Create booking | 20 | 304 | 307 | 307 |
| Manage - Update booking | 20 | 304 | 308 | 308 |
| Manage - Read booking | 20 | 304 | 309 | 309 |
| Manage - Delete booking | 20 | 304 | 307 | 307 |
| Manage - Confirm deleted | 20 | 304 | 307 | 307 |

- **Response times were steady.** Most requests took about 300 ms.
- **First requests were slower.** The 12 requests that opened a new connection averaged 1001 ms. The other 216 averaged 305 ms. This is why logging in and listing look slower.
- **An earlier 10-user run failed.** 51 of 189 requests failed because the site reset about 30 seconds in. Requests froze for up to 5 seconds, booking numbers started again from the beginning, and existing logins stopped working. The settings and limit were not changed for the second run.
- **What this does not show:** 10 users on a shared demo site says nothing about its maximum load. The times also include the distance between the test computer and the server.
