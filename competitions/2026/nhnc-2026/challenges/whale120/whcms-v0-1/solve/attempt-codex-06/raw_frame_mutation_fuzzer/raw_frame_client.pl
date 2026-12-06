#!/usr/bin/env perl
use strict;
use warnings;
use IO::Socket::UNIX;
use IO::Select;

sub hx { unpack("H*", $_[0] // "") }
my $sock_path = $ENV{"SOCK_PATH"} // die "SOCK_PATH missing\n";
my $frames_path = $ENV{"FRAMES_HEX"} // die "FRAMES_HEX missing\n";
my $sock = IO::Socket::UNIX->new(Type => SOCK_STREAM(), Peer => $sock_path);
if (!$sock) { print "{\"kind\":\"connect_error\",\"value\":\"$!\"}\n"; exit 2; }
$sock->autoflush(1);
print $sock "GET /ws HTTP/1.1\r\nHost: whcms.local\r\nUpgrade: websocket\r\nConnection: Upgrade\r\nSec-WebSocket-Key: dGhlIHNhbXBsZSBub25jZQ==\r\nSec-WebSocket-Version: 13\r\n\r\n";
my $sel = IO::Select->new($sock);
my $buf = "";
while ($buf !~ /\r\n\r\n/s) {
  my $chunk = "";
  my $r = sysread($sock, $chunk, 4096);
  last unless defined($r) && $r > 0;
  $buf .= $chunk;
}
print "{\"kind\":\"handshake\",\"hex\":\"".hx($buf)."\"}\n";
if ($sel->can_read(0.2)) {
  my $chunk = "";
  sysread($sock, $chunk, 4096);
  print "{\"kind\":\"initial\",\"hex\":\"".hx($chunk)."\"}\n";
}
open(my $fh, "<", $frames_path) or die "open frames: $!\n";
while (my $line = <$fh>) {
  chomp $line; next if $line eq "";
  my $raw = pack("H*", $line);
  print $sock $raw;
  print "{\"kind\":\"sent\",\"hex\":\"$line\"}\n";
  for (1..3) {
    last unless $sel->can_read(0.2);
    my $chunk = "";
    my $r = sysread($sock, $chunk, 4096);
    last unless defined($r) && $r > 0;
    print "{\"kind\":\"recv\",\"hex\":\"".hx($chunk)."\"}\n";
  }
}
close($fh);
close($sock);
