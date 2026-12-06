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

run_sql "identity" "select @@version as version, SUSER_SNAME() as login_name, USER_NAME() as user_name, DB_NAME() as db_name;"
run_sql "tables and columns" "select t.name as table_name, c.name as column_name, ty.name as type_name from sys.tables t join sys.columns c on c.object_id=t.object_id join sys.types ty on c.user_type_id=ty.user_type_id order by t.name,c.column_id;"
run_sql "worker permissions" "select pr.state_desc, pr.permission_name, s.name as schema_name, o.name as object_name, o.type_desc from sys.database_permissions pr left join sys.objects o on pr.major_id=o.object_id left join sys.schemas s on o.schema_id=s.schema_id where grantee_principal_id=USER_ID() or grantee_principal_id in (select role_principal_id from sys.database_role_members where member_principal_id=USER_ID()) order by pr.permission_name, object_name;"
run_sql "procedure definitions" "select s.name as schema_name, o.name as proc_name, OBJECT_DEFINITION(o.object_id) as definition from sys.objects o join sys.schemas s on o.schema_id=s.schema_id where o.type in ('P','PC','X') order by s.name,o.name;"
run_sql "direct table read tests" "select top 5 * from dbo.flags; select top 5 * from dbo.workers;"
