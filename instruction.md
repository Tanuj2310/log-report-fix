# Access Log Report

There is an Apache-style access log at `/app/access.log`. Parse it and write a
JSON summary report to `/app/report.json`.

The report must be a single JSON object with exactly these three keys:

- `total_requests` (integer): the total number of requests (non-empty lines)
  in the log.
- `unique_ips` (integer): the number of distinct client IP addresses that
  made requests (the first field of each log line).
- `top_path` (string): the request path (e.g. `/index.html`) that was
  requested most often. If multiple paths are tied for the most requests,
  any one of the tied paths is acceptable.

## Success criteria

1. `/app/report.json` exists and contains a single valid JSON object.
2. The object contains `total_requests`, `unique_ips`, and `top_path`, with
   the correct types (two integers and one string).
3. `total_requests` exactly matches the number of requests in
   `/app/access.log`.
4. `unique_ips` exactly matches the number of distinct client IPs in the log.
5. `top_path` is one of the path(s) with the highest request count in the
   log.
