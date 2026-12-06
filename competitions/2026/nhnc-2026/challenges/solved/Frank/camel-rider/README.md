# Camel rider  ·  Frank · 500 pts

## Challenge

**Remote:** `http://chal3.teagod.tech:14514`

Jail
  
> Hint: flag.txt

## Handout

_(none)_

## Analysis

- Perl eval jail. Literal `open`/`readline`/quotes are filtered, but Perl's diamond operator can implicitly open files from `@ARGV`; payload `@ARGV=q(flag.txt);print <>` reads the hinted `flag.txt`.
- Anti-automation trap: the jail emits a **varying/decoy flag** per read (skeleton-similar, ~5 chars differ each time, e.g. decoy `NHNC{nf8fnibf2fhiqfwbqubYmoyt3191qv3rs}`), so local nonce-gated fresh-instance reproduction never confirms — only the CTFd accept is ground truth. Instances also expire in minutes.
