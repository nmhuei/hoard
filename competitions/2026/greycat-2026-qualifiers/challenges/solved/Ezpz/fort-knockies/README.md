# Fort Knockies  ·  Ezpz

## Challenge
_(Challenge description from CTFd not captured.)_

## Handout
```
handout/
└── fort-knockies.tar.gz
```

## Analysis
- Offline challenge — OCI image tarball, RepoTag `fortknocks:hard`; name puns on port knocking.
- Archive contains an OCI image export structure (blobs/sha256, manifest.json, oci-layout).
- Attack surface: inspect layer history/config + per-layer filesystem diffs for deleted/hidden files.

## Dead ends
- (none recorded)
