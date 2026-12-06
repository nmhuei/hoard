# UOV key provenance report

## Verdict
- `uov_key_is_fixed_across_inits`: `False`
- `public_key_is_fixed_across_inits`: `False`
- `instance_id_is_embedded_but_not_a_seed_by_itself`: `True`
- `private_key_generation_consumes_random_bytes`: `True`
- `private_key_written_before_signer_secret`: `True`

## Checks
- `private_unique`: `True`
- `public_unique`: `True`
- `instance_unique`: `True`
- `private_instance_matches_meta`: `True`
- `public_instance_matches_meta`: `True`

## Hook summary
- `random_arg_counts`: `{'1': 13487, '16': 3, '32': 1}`
- `uov_private_write_line`: `13696`
- `public_key_write_line`: `13699`
- `signer_secret_write_line`: `13698`
- `instance_random_matches`: `[{'arg': 16, 'hex': '0a9f96dff606147d63fe63945f285970', 'len': 16, 'line': 13527}]`
- `secret_random_matches`: `[{'arg': 32, 'hex': '565e52e1a3c070a42220b08ebd9fd80081e966de5159dce4b1117c9d4529b68b', 'len': 32, 'line': 13697}]`

## Sample hashes
- `run-0` instance `65ade7acaccaca28c89f1595e2e457ac` private `ee284f1894dd3d9b92f90d06f5d31ee8e900a3bbba35d7a103721a3523812d5a` public `33d3d70297450e766aba0eedc28570a5404a53d26499d566dacf70b6e031fb04` first_c `144`
- `run-1` instance `d957734736aae3ea9b0aada83bcdf247` private `3beb50ef47a1184e477a9150377cc47bdef6b76fd657f80ecd6a9fbe4614eddb` public `6d6db1049ec496ce7be9c04f55b7d663ab021b731d44b445b037fb92441c5aa0` first_c `200`
- `run-2` instance `ed8bd6640fa7290c94f6ca505fad1de4` private `9eee2c6b57a3d080f5a30a3a608fcecb7761470deeee49ab2c53a5e95506a51d` public `4009782cc5d2548e9677fb58a768b5235825957849c18fbd52c495a931e3684c` first_c `231`
- `run-3` instance `17704e12aebd3371bdc0895274f449dd` private `b04a39e2068b0d525fa691cf069c1ed7d1af29dd291e55dfae535f897104ff17` public `2fc5c88899abb3b8f4451e3b1811d879def9d7d093df30f2601f66aa954a896c` first_c `168`
- `run-4` instance `dfa66adfbc4165e9a2f91b6154b03211` private `5a7292b94166258790f37809f2c04c582c6f56e003851975b6e37a23540a897d` public `cb55e9c9299251242f925e0c5fa9402b9fe3fb7c7cae07e952d0b08c154b7878` first_c `59`
