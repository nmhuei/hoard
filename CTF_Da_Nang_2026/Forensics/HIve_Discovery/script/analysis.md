# Analysis: HIve Discovery (independent of the supplied writeup)

`challenge/DDC-images/ddc2026-image.raw` is an MBR image. Its NTFS partition
starts at sector 56. The Sleuth Kit file listing identifies the active SOFTWARE
hive as inode `3572-128-3`:

```text
WINDOWS/system32/config/software
```

The hive was extracted from that inode using `icat -o 56`, then the Run key was
exported with `reged`:

```text
[HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Windows\CurrentVersion\Run]
"VMware User Process"="\"C:\\Program Files\\VMware\\VMware Tools\\vmtoolsd.exe\" -n vmusr"
"698FCE57T"="C:\\Windows\\System32\\vmx64to32.exe"
```

`vmx64to32.exe` (inode `3943-128-4`) and `libmainDLL-3.dll` (inode
`4046-128-4`) are both present in `WINDOWS/system32`. Static inspection shows
that the EXE loads the DLL, calls its `ConnectToUrl` export, and passes
`https://vku.udn.vn`; the DLL uses `myUrlConnector/1.3` with WinINet. This
confirms that the non-VMware Run entry is the persistence chain named in the
prompt.

## Execution and network corroboration

`WINDOWS/Prefetch/VMX64TO32.EXE-1AA8A9D1.pf` is an XP Prefetch v17 artefact.
Its run count is `1` and its final execution time is `2026-09-16
08:39:49.006 +07`. Its referenced-file list includes both
`LIBMAINDLL-3.DLL` and `WININET.DLL`. This is execution evidence for the
EXE-to-DLL-to-network code path, rather than merely a static association.

The EXE and DLL were created in `WINDOWS\\system32` at `2026-09-15
21:17:21 +07` and `21:17:22 +07`, respectively. The user-level Run keys for
`Admin` and `Dragons` contain no values, so the suspicious persistence is the
machine-wide HKLM Run value above. The active system control set is
`ControlSet001` and no payload-named Windows service was found.

The Admin IE history/cache databases do not record `vku.udn.vn`. Therefore
the static URL and User-Agent are strong network indicators, but the image
does not independently prove the HTTP request succeeded.

The deleted VMDK was also converted read-only for corroboration. Its SOFTWARE
hive has the same SHA-256 as the raw image's extracted hive and yields the same
Run value. No supplied writeup was consulted for these findings.

## Rejected hypothesis

The contest validator rejected `flag{698FCE57T}`. It is therefore documented
only as the active Run **value name**, not as the flag. A subsequent search of
the NTFS `$LogFile` and all recoverable System Restore SOFTWARE hives found no
embedded flag or encoded replacement value. Historical snapshots instead show
an earlier `VideoDriver -> C:\\WINDOWS\\system32\\vmx32to64.exe` Run entry.

The launcher performs no decoding and consumes no server response: it creates
the literal `https://vku.udn.vn`, passes it to `ConnectToUrl`, and the DLL
only calls `InternetOpenUrlA`. A controlled retrieval of that URL returns the
ordinary VKU web page rather than challenge data; the endpoint was also
rejected by the contest validator. It is an IOC, not an answer.

## Deep recovery follow-up

The raw image is truncated near its end, so the recoverable VMDK was also used
to inspect that region. It adds no alternate Run entry or hidden stream. An
old `VMX32TO64.EXE` prefetch record and two carved, identical copies of an old
`libmainDLL.dll` show the same simple URL-checking exercise; the older binary
also has no flag material. The payload files have only their unnamed `$DATA`
streams. A whole-image scan for ASCII and UTF-16 `flag{` finds one apparent
match inside binary `ConfigFlags` registry data, which is a false positive.

Thus the data currently supports one complete, non-speculative persistence
chain, but not a validated challenge answer:

```text
HKLM\\...\\CurrentVersion\\Run value data
  C:\\Windows\\System32\\vmx64to32.exe
    -> libmainDLL-3.dll!ConnectToUrl
      -> https://vku.udn.vn
```

`698FCE57T` is only the *value name*. Neither it nor the endpoint is treated
as the answer; recovery work must identify additional evidence in the image.

## Deployment sequence recovered from the accompanying cleanup tool

`C:\\Labs\\LabRemove.exe` was executed at `2026-09-15 21:04:43 +07`, thirteen
minutes before the current EXE and DLL were created. Its data blocks are past
the truncated end of the supplied raw image, but are recoverable from the
matching VMDK. Its literals and imports prove that it:

```text
kills vmx32to64.exe
deletes c:\\Windows\\System32\\vmx32to64.exe
deletes the Run value VideoDriver
```

The timeline then records `vmx64to32.exe` and `libmainDLL-3.dll` at
21:17:21/21:17:22 and Prefetch for `REG.EXE` at 21:58:59. This is a migration
from the old `VideoDriver` persistence lab artifact to the sole current Run
value `698FCE57T`; it does not invoke or derive a hardware serial.

## Hardware-serial hypothesis disproved

The string `WD-WM3493798728` is present in the raw image at byte offsets
`12885416724` and `13398448916`, but both occurrences are the literal example
text in the WMI `Win32_PhysicalMedia` class documentation:

```text
Example: WD-WM3493798728 for a disk serial number.
```

It is not an instance value for this VM. The actual enumerated system disk is
`VMware, VMware Virtual S SCSI Disk Device` with instance
`SCSI\\Disk&Ven_VMware_&Prod_VMware_Virtual_S&Rev_1.0\\4&5fcaafc&0&000`.
Furthermore, import-table inspection of `vmx64to32.exe` and its DLL shows no
WMI, disk, volume, BIOS, or serial-number API. The executable imports only
the DLL-loading functions and uses its C runtime `system` call for
`taskkill /f /im cmd.exe`; the DLL imports WinINet only. There is no image
evidence for a payload-derived dynamic hardware serial.
