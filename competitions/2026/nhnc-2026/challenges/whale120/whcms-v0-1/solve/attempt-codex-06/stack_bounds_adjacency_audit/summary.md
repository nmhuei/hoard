# Stack Bounds Adjacency Audit

- auth overlap risks: `0`
- conclusion: All attacker-sized frame/field buffers sit at much higher rsp offsets than the auth state. Their bounded forward writes cannot reach auth_flag/username/role; overruns would move toward later scratch/canary, not downward into auth slots.

## Ordered Regions
- `auth_flag` `auth_state` `0x60..0x64`
- `username_state` `auth_state` `0x64..0x84`
- `role_state` `auth_state` `0x84..0x94`
- `process/stat_work` `work` `0xa0..0x1a0`
- `role_field_tmp` `parser_tmp` `0x10140..0x10150`
- `exp_field_tmp` `parser_tmp` `0x10150..0x10160`
- `type_field_tmp` `parser_tmp` `0x10170..0x10190`
- `username_field_tmp` `parser_tmp` `0x10190..0x101b0`
- `sig_bytes_tmp` `parser_tmp` `0x101f0..0x10218`
- `token_sig_ascii_tmp` `parser_tmp` `0x10220..0x102a0`
- `name_field_tmp` `parser_tmp` `0x102a0..0x106a0`
- `ws_frame_payload` `frame` `0x126a0..0x136a1`
- `http_handshake_buf` `handshake` `0x136b0..0x156b0`
- `handshake_accept_buf` `handshake` `0x156b0..0x157b0`
- `stack_canary_saved` `canary` `0x176b8..0x176c0`

## Closest Writers To Auth
- `role_field_tmp` -> `role_state` distance `65708` overlap `False` range `0x10140..0x10150`
- `role_field_tmp` -> `username_state` distance `65724` overlap `False` range `0x10140..0x10150`
- `exp_field_tmp` -> `role_state` distance `65724` overlap `False` range `0x10150..0x10160`
- `exp_field_tmp` -> `username_state` distance `65740` overlap `False` range `0x10150..0x10160`
- `role_field_tmp` -> `auth_flag` distance `65756` overlap `False` range `0x10140..0x10150`
- `type_field_tmp` -> `role_state` distance `65756` overlap `False` range `0x10170..0x10190`
- `exp_field_tmp` -> `auth_flag` distance `65772` overlap `False` range `0x10150..0x10160`
- `type_field_tmp` -> `username_state` distance `65772` overlap `False` range `0x10170..0x10190`
- `username_field_tmp` -> `role_state` distance `65788` overlap `False` range `0x10190..0x101b0`
- `type_field_tmp` -> `auth_flag` distance `65804` overlap `False` range `0x10170..0x10190`
- `username_field_tmp` -> `username_state` distance `65804` overlap `False` range `0x10190..0x101b0`
- `username_field_tmp` -> `auth_flag` distance `65836` overlap `False` range `0x10190..0x101b0`
