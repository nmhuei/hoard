use strict;
use warnings;
use IO::Socket::INET;
my $method = $ENV{"REQ_METHOD"} // "GET";
my $path = $ENV{"REQ_PATH"} // "/";
my $body = $ENV{"REQ_BODY"} // "";
my $secret = $ENV{"REQ_SECRET"} // "";
my $sock = IO::Socket::INET->new(
  PeerAddr => "127.0.0.1",
  PeerPort => 9100,
  Proto => "tcp",
  Timeout => 5,
);
if (!$sock) {
  print "CLIENT_ERROR connect $!\n";
  exit 2;
}
my $req = "$method $path HTTP/1.1\r\nHost: 127.0.0.1:9100\r\nConnection: close\r\n";
if (length($secret)) {
  $req .= "x-whcms-internal: $secret\r\n";
}
if (length($body)) {
  $req .= "Content-Type: application/json\r\n";
  $req .= "Content-Length: " . length($body) . "\r\n";
}
$req .= "\r\n";
$req .= $body;
print $sock $req;
shutdown($sock, 1);
local $/;
my $resp = <$sock>;
print $resp if defined $resp;
close($sock);
