# Access log report

An Apache-style access log is provided at:

`/app/access.log`

Your task is to analyze the log and write a JSON report to:

`/app/report.json`

## Success criteria

1. Create a valid JSON file at `/app/report.json`.

2. The JSON object must contain **exactly** these five top-level keys:

   - `total_requests`
   - `unique_ips`
   - `client_ips`
   - `path_counts`
   - `top_path`

3. `total_requests` must be the integer number of non-empty lines in `access.log`.

4. `unique_ips` must be the integer number of distinct client IP addresses found in the log.

5. `client_ips` must be a JSON array containing every distinct client IP address exactly once, sorted in ascending lexicographic order.

6. `path_counts` must be a JSON object mapping each requested HTTP path to the number of requests for that path.

7. `top_path` must be the requested path with the highest request count. If multiple paths are tied for the highest count, choose the lexicographically smallest path.

## Notes

- Ignore blank lines in the input.
- Count every non-empty request regardless of HTTP method or response status.
- The output must be valid UTF-8 encoded JSON.
- Do not create any files other than `/app/report.json`.
