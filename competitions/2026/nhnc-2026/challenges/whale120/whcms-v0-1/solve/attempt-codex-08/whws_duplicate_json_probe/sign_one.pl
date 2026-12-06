use strict; use warnings; use IO::Socket::INET;
my $body = $ENV{"BODY"} // die "BODY missing\n";
my $secret = $ENV{"SECRET"} // die "SECRET missing\n";
my $s = IO::Socket::INET->new(PeerAddr=>"127.0.0.1", PeerPort=>9100, Proto=>"tcp", Timeout=>5) or die "connect signer: $!\n";
binmode($s);
print $s "POST /sign-token HTTP/1.1\r\nHost: x\r\nContent-Type: application/json\r\nContent-Length: ".length($body)."\r\nx-whcms-internal: $secret\r\nConnection: close\r\n\r\n$body";
local $/; my $raw = <$s>; close $s;
if ($raw !~ /^HTTP\/\S+\s+200\b/s) { die $raw; }
if ($raw =~ /"token"\s*:\s*"([^"]+)"/s) { print "$1\n"; exit 0; }
die "token missing\n$raw\n";
