#!/usr/bin/env bash
set -euo pipefail

cat > warning_payload.sample <<'EOF'
<br />
<b>Warning</b>:  md5_file(/no/such/file
echo CODEX_SHELL_LINE_EXECUTED
): Failed to open stream
EOF

sh -c "$(cat warning_payload.sample)" > shell_warning_payload.out 2>&1 || true
cat shell_warning_payload.out

cat > log_payload.sample <<'EOF'
PHP Warning: md5_file(/no/such/file
echo CODEX_LOG_LINE_EXECUTED
): Failed to open stream
EOF

sh -c "$(cat log_payload.sample)" > shell_log_payload.out 2>&1 || true
cat shell_log_payload.out
