#!/usr/bin/env bash
set -euo pipefail

export DEBIAN_FRONTEND=noninteractive
if ! command -v tsql >/dev/null 2>&1; then
  apt-get update -qq
  apt-get install -y -qq freetds-bin >/dev/null
fi

HOST="challenges.ringzer0ctf.com"
PORT="10370"
USER="worker"
PASS="NorthSec2023!"

run_sql() {
  local label="$1"
  local sql="$2"
  printf '\n===== %s =====\n' "$label"
  {
    printf '%s\n' "$sql"
    printf 'go\n'
    printf 'exit\n'
  } | tsql -H "$HOST" -p "$PORT" -U "$USER" -P "$PASS" -D god
}

run_sql "version and login context" "select @@version as version, SYSTEM_USER as system_user, USER_NAME() as db_user, DB_NAME() as db_name;"
run_sql "visible databases" "select name from sys.databases order by name;"
run_sql "visible procedures" "select s.name as schema_name, o.name as proc_name, o.type_desc from sys.objects o join sys.schemas s on o.schema_id=s.schema_id where o.type in ('P','PC','X') order by s.name,o.name;"
run_sql "procedure metadata" "select OBJECT_ID(N'dbo.ExecuteMeIfYouCan') as dbo_id, OBJECT_DEFINITION(OBJECT_ID(N'dbo.ExecuteMeIfYouCan')) as definition;"
run_sql "execute target proc no args" "exec dbo.ExecuteMeIfYouCan;"
