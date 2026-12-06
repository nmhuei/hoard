# NeuroLegacy analysis

No local binary or source was distributed, so the service was analyzed through
its published endpoint. `status` reveals a non-PIE `admin_hook` at `0x6020c0`
and `win` at `0x400964`. It also identifies glibc 2.23.

An `alloc 0 32` chunk has its top-chunk size word at 40 bytes past the returned
user pointer. The unchecked `write 0` overwrites that word with `-1`. House of
Force then uses a wrapped allocation size to position the top chunk at
`admin_hook - 0x10`; the next allocation returns a buffer beginning exactly at
`admin_hook`. Writing `win` there and choosing `admin` executes the flag
function.

The command parser reads sizes as signed decimals, so the wrapped force size
must be sent as its negative decimal representation.
