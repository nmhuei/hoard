# Multi-Connection State Bleed

- process_ok_labels: `['admin_process_open_baseline']`
- nonadmin_process_ok_labels: `[]`

## Responses
- `admin_conn_auth_open`: `['{"type":"ready"}', '{"type":"auth","ok":true}']`
- `unauth_process_while_admin_open`: `['{"type":"ready"}', '{"type":"error","message":"not allowed"}']`
- `member_process_while_admin_open`: `['{"type":"ready"}', '{"type":"auth","ok":true}', '{"type":"error","message":"not allowed"}']`
- `admin_process_open_baseline`: `['{"type":"ready"}', '{"type":"auth","ok":true}', '{"type":"process","ok":true,"folder":"939665268","count":1}']`
- `unauth_process_after_admin_close`: `['{"type":"ready"}', '{"type":"error","message":"not allowed"}']`
