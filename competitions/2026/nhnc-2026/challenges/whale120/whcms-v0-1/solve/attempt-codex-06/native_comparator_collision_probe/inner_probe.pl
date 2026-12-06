
use strict;
use warnings;
use IO::Socket::INET;
use IO::Socket::UNIX;

my $roles_path = $ENV{"ROLES"};
my $out_path = $ENV{"OUT"};
my $secret = $ENV{"SECRET"};
my $sock_path = $ENV{"SOCK"};
my $process_name = "collide;printf COLLIDE>&4;.png";

sub jesc {
    my ($s) = @_;
    $s = "" unless defined $s;
    $s =~ s/\\/\\\\/g;
    $s =~ s/"/\\"/g;
    $s =~ s/\r/\\r/g;
    $s =~ s/\n/\\n/g;
    $s =~ s/([\x00-\x1f])/sprintf("\\u%04x", ord($1))/eg;
    return '"' . $s . '"';
}

sub sign_role {
    my ($role) = @_;
    my $body = '{"username":"whale","role":' . jesc($role) . '}';
    my $s = IO::Socket::INET->new(PeerAddr => "127.0.0.1", PeerPort => 9100, Proto => "tcp", Timeout => 4);
    die "signer_connect_failed" unless $s;
    print $s "POST /sign-token HTTP/1.1\r\nHost: 127.0.0.1:9100\r\nContent-Type: application/json\r\nContent-Length: " . length($body) . "\r\nx-whcms-internal: $secret\r\nConnection: close\r\n\r\n$body";
    local $/;
    my $raw = <$s>;
    close $s;
    my ($status) = $raw =~ m{^HTTP/\S+\s+(\d+)};
    my ($token) = $raw =~ m{"token"\s*:\s*"([^"]+)"};
    return ($status || 0, $token || "");
}

sub recv_exact {
    my ($s, $n) = @_;
    my $buf = "";
    while (length($buf) < $n) {
        my $tmp = "";
        my $r = sysread($s, $tmp, $n - length($buf));
        return undef unless $r;
        $buf .= $tmp;
    }
    return $buf;
}

sub recv_frame {
    my ($s) = @_;
    eval {
        local $SIG{ALRM} = sub { die "timeout\n" };
        alarm 1;
        my $h = recv_exact($s, 2);
        alarm 0;
        return undef unless defined $h;
        my ($b1, $b2) = unpack("CC", $h);
        my $n = $b2 & 0x7f;
        if ($n == 126) {
            $n = unpack("n", recv_exact($s, 2));
        } elsif ($n == 127) {
            my @q = unpack("NN", recv_exact($s, 8));
            $n = $q[0] * 4294967296 + $q[1];
        }
        my $mask = ($b2 & 0x80) ? recv_exact($s, 4) : "";
        my $data = recv_exact($s, $n);
        if ($mask) {
            my $out = "";
            for my $i (0 .. length($data)-1) {
                $out .= chr(ord(substr($data,$i,1)) ^ ord(substr($mask,$i % 4,1)));
            }
            $data = $out;
        }
        return $data;
    } || undef;
}

sub frame_text {
    my ($txt) = @_;
    my $mask = "Role";
    my $n = length($txt);
    my $hdr = $n < 126 ? pack("CC", 0x81, 0x80 | $n) : pack("CCn", 0x81, 0x80 | 126, $n);
    my $masked = "";
    for my $i (0 .. $n-1) {
        $masked .= chr(ord(substr($txt,$i,1)) ^ ord(substr($mask,$i % 4,1)));
    }
    return $hdr . $mask . $masked;
}

sub ws_test {
    my ($token) = @_;
    my $s = IO::Socket::UNIX->new(Type => SOCK_STREAM(), Peer => $sock_path);
    die "ws_connect_failed" unless $s;
    print $s "GET /ws HTTP/1.1\r\nHost: x\r\nUpgrade: websocket\r\nConnection: Upgrade\r\nSec-WebSocket-Key: dGhlIHNhbXBsZSBub25jZQ==\r\nSec-WebSocket-Version: 13\r\n\r\n";
    my $hs = "";
    while ($hs !~ /\r\n\r\n/) {
        my $tmp = "";
        sysread($s, $tmp, 1024);
        $hs .= $tmp;
    }
    my @recv = ();
    my $r = recv_frame($s);
    push @recv, $r if defined $r;
    for my $msg (
        '{"type":"auth","token":' . jesc($token) . '}',
        '{"type":"process","name":' . jesc($process_name) . '}'
    ) {
        print $s frame_text($msg);
        while (defined(my $got = recv_frame($s))) {
            push @recv, $got;
        }
    }
    close $s;
    return @recv;
}

open my $rf, "<", $roles_path or die $!;
my @roles = map { chomp; $_ } <$rf>;
close $rf;
open my $of, ">", $out_path or die $!;
for my $role (@roles) {
    eval {
        my ($status, $token) = sign_role($role);
        my @recv = $token ? ws_test($token) : ();
        print $of '{"role":' . jesc($role) . ',"sign_status":' . int($status) . ',"signed":' . ($token ? "true" : "false") . ',"recv":[' . join(",", map { jesc($_) } @recv) . "]}\n";
    } or do {
        my $err = $@ || "unknown";
        print $of '{"role":' . jesc($role) . ',"error":"perl","message":' . jesc($err) . "}\n";
    };
    select undef, undef, undef, 0.01;
}
close $of;
