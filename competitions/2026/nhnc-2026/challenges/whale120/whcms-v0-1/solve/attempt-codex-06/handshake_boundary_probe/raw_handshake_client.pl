#!/usr/bin/env perl
use strict;
use warnings;
use IO::Socket::UNIX;
use IO::Select;

my $sock_path = $ENV{"SOCK_PATH"} // die "SOCK_PATH missing\n";
my $req_path = $ENV{"REQ_PATH"} // die "REQ_PATH missing\n";
open(my $fh, "<:raw", $req_path) or die "open req: $!\n";
local $/;
my $req = <$fh>;
close($fh);

my $sock = IO::Socket::UNIX->new(Type => SOCK_STREAM(), Peer => $sock_path);
if (!$sock) {
  print "{\"kind\":\"connect_error\",\"value\":\"$!\"}\n";
  exit 2;
}
$sock->autoflush(1);
print $sock $req;
my $sel = IO::Select->new($sock);
my $buf = "";
for (1..10) {
  last unless $sel->can_read(0.25);
  my $chunk = "";
  my $r = sysread($sock, $chunk, 4096);
  last unless defined($r) && $r > 0;
  $buf .= $chunk;
}
$buf =~ s/\\/\\\\/g;
$buf =~ s/"/\\"/g;
$buf =~ s/\r/\\r/g;
$buf =~ s/\n/\\n/g;
print "{\"kind\":\"recv\",\"value\":\"$buf\"}\n";
close($sock);
