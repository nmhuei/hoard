#!/usr/bin/env perl
use strict;
use warnings;
use IO::Socket::UNIX;
use IO::Select;

my $sock_path = $ENV{"SOCK_PATH"} // die "SOCK_PATH missing\n";
my $frames_hex = $ENV{"FRAMES_HEX"} // die "FRAMES_HEX missing\n";

sub esc {
    my ($s) = @_;
    $s = "" unless defined $s;
    $s =~ s/\\/\\\\/g;
    $s =~ s/"/\\"/g;
    $s =~ s/\r/\\r/g;
    $s =~ s/\n/\\n/g;
    $s =~ s/\t/\\t/g;
    $s =~ s/([[:cntrl:]])/sprintf("\\u%04x", ord($1))/eg;
    return $s;
}

sub emit {
    my ($kind, $value) = @_;
    print "{\"kind\":\"" . esc($kind) . "\",\"value\":\"" . esc($value) . "\"}\n";
}

sub read_exact {
    my ($sock, $n) = @_;
    my $buf = "";
    while (length($buf) < $n) {
        my $chunk = "";
        my $r = sysread($sock, $chunk, $n - length($buf));
        return undef unless defined($r) && $r > 0;
        $buf .= $chunk;
    }
    return $buf;
}

sub recv_frame {
    my ($sock, $timeout) = @_;
    my $sel = IO::Select->new($sock);
    return undef unless $sel->can_read($timeout);
    my $h = read_exact($sock, 2);
    return undef unless defined $h;
    my ($b1, $b2) = unpack("CC", $h);
    my $len = $b2 & 0x7f;
    if ($len == 126) {
        my $x = read_exact($sock, 2);
        return undef unless defined $x;
        $len = unpack("n", $x);
    } elsif ($len == 127) {
        my $x = read_exact($sock, 8);
        return undef unless defined $x;
        my @v = unpack("NN", $x);
        $len = $v[1];
    }
    my $mask = "";
    if ($b2 & 0x80) {
        $mask = read_exact($sock, 4);
        return undef unless defined $mask;
    }
    my $data = read_exact($sock, $len);
    return undef unless defined $data;
    if (length($mask) == 4) {
        my @m = unpack("C4", $mask);
        my @d = unpack("C*", $data);
        for my $i (0..$#d) {
            $d[$i] ^= $m[$i % 4];
        }
        $data = pack("C*", @d);
    }
    return $data;
}

open(my $fh, "<", $frames_hex) or die "open frames: $!\n";
my $raw_frames = "";
while (my $line = <$fh>) {
    chomp $line;
    next if $line eq "";
    $raw_frames .= pack("H*", $line);
}
close($fh);

my $sock = IO::Socket::UNIX->new(Type => SOCK_STREAM(), Peer => $sock_path);
if (!$sock) {
    emit("connect_error", "$!");
    exit 2;
}
$sock->autoflush(1);
my $req = "GET /ws HTTP/1.1\r\n"
    . "Host: whcms.local\r\n"
    . "Upgrade: websocket\r\n"
    . "Connection: Upgrade\r\n"
    . "Sec-WebSocket-Key: dGhlIHNhbXBsZSBub25jZQ==\r\n"
    . "Sec-WebSocket-Version: 13\r\n\r\n";
print $sock $req . $raw_frames;
emit("sent_early_bytes", length($raw_frames));

my $hs = "";
while ($hs !~ /\r\n\r\n/s) {
    my $chunk = "";
    my $r = sysread($sock, $chunk, 1024);
    last unless defined($r) && $r > 0;
    $hs .= $chunk;
}
emit("handshake", $hs);
for (1..8) {
    my $r = recv_frame($sock, 1.0);
    last unless defined $r;
    emit("recv", $r);
}
close($sock);
