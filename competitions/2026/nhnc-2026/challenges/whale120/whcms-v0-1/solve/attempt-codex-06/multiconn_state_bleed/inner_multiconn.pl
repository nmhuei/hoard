
use strict;
use warnings;
use IO::Socket::INET;
use IO::Socket::UNIX;

my $secret = $ENV{"SECRET"};
my $sock_path = $ENV{"SOCK"};
my $out_path = $ENV{"OUT"};
my $pname = "multi;printf MULTI>&4;.png";

sub jesc {
  my ($s)=@_; $s="" unless defined $s;
  $s =~ s/\\/\\\\/g; $s =~ s/"/\\"/g; $s =~ s/\r/\\r/g; $s =~ s/\n/\\n/g;
  return '"' . $s . '"';
}

sub sign_token {
  my ($u,$r)=@_;
  my $body = '{"username":'.jesc($u).',"role":'.jesc($r).'}';
  for my $try (1..50) {
    my $s = IO::Socket::INET->new(PeerAddr=>"127.0.0.1", PeerPort=>9100, Proto=>"tcp", Timeout=>4);
    if ($s) {
      print $s "POST /sign-token HTTP/1.1\r\nHost: x\r\nContent-Type: application/json\r\nContent-Length: ".length($body)."\r\nx-whcms-internal: $secret\r\nConnection: close\r\n\r\n$body";
      local $/; my $raw = <$s>; close $s;
      my ($tok) = $raw =~ /"token"\s*:\s*"([^"]+)"/;
      return $tok if $tok;
    }
    select undef, undef, undef, 0.1;
  }
  die "no_token $u/$r";
}

sub recv_exact {
  my ($s,$n)=@_; my $buf="";
  while (length($buf)<$n) { my $tmp=""; my $r=sysread($s,$tmp,$n-length($buf)); return undef unless $r; $buf.=$tmp; }
  return $buf;
}

sub recv_frame {
  my ($s,$timeout)=@_; $timeout = 1 unless defined $timeout;
  eval {
    local $SIG{ALRM}=sub{die "timeout\n"}; alarm $timeout;
    my $h=recv_exact($s,2); alarm 0; return undef unless defined $h;
    my ($b1,$b2)=unpack("CC",$h); my $n=$b2&0x7f;
    if ($n==126) { $n=unpack("n", recv_exact($s,2)); }
    elsif ($n==127) { my @q=unpack("NN", recv_exact($s,8)); $n=$q[0]*4294967296+$q[1]; }
    my $mask=($b2&0x80)?recv_exact($s,4):"";
    my $data=recv_exact($s,$n); return undef unless defined $data;
    if ($mask) { my $out=""; for my $i (0..length($data)-1) { $out .= chr(ord(substr($data,$i,1)) ^ ord(substr($mask,$i%4,1))); } $data=$out; }
    return $data;
  } || undef;
}

sub frame_text {
  my ($txt)=@_; my $mask="Mcon"; my $n=length($txt);
  my $hdr = $n < 126 ? pack("CC",0x81,0x80|$n) : pack("CCn",0x81,0x80|126,$n);
  my $masked=""; for my $i (0..$n-1) { $masked .= chr(ord(substr($txt,$i,1)) ^ ord(substr($mask,$i%4,1))); }
  return $hdr.$mask.$masked;
}

sub open_ws {
  my $s=IO::Socket::UNIX->new(Type=>SOCK_STREAM(), Peer=>$sock_path) or die "ws_connect";
  print $s "GET /ws HTTP/1.1\r\nHost: x\r\nUpgrade: websocket\r\nConnection: Upgrade\r\nSec-WebSocket-Key: dGhlIHNhbXBsZSBub25jZQ==\r\nSec-WebSocket-Version: 13\r\n\r\n";
  my $hs=""; while ($hs !~ /\r\n\r\n/) { my $tmp=""; sysread($s,$tmp,1024); $hs.=$tmp; }
  my @recv=(); my $r=recv_frame($s,1); push @recv,$r if defined $r;
  return ($s,\@recv);
}

sub send_json {
  my ($s,$recvs,$msg)=@_;
  print $s frame_text($msg);
  while (defined(my $r=recv_frame($s,1))) { push @$recvs,$r; }
}

sub auth_msg { my ($tok)=@_; return '{"type":"auth","token":'.jesc($tok).'}'; }
sub proc_msg { return '{"type":"process","name":'.jesc($pname).'}'; }

my $admin = sign_token("whale","admin");
my $member = sign_token("reader","member");
my @rows;

# Keep an authenticated admin connection open while probing other fresh connections.
my ($admin_s,$admin_recv)=open_ws();
send_json($admin_s,$admin_recv,auth_msg($admin));
push @rows, {label=>"admin_conn_auth_open", recv=>[@$admin_recv]};

my ($u1,$u1r)=open_ws();
send_json($u1,$u1r,proc_msg());
push @rows, {label=>"unauth_process_while_admin_open", recv=>[@$u1r]};
close $u1;

my ($m1,$m1r)=open_ws();
send_json($m1,$m1r,auth_msg($member));
send_json($m1,$m1r,proc_msg());
push @rows, {label=>"member_process_while_admin_open", recv=>[@$m1r]};
close $m1;

send_json($admin_s,$admin_recv,proc_msg());
push @rows, {label=>"admin_process_open_baseline", recv=>[@$admin_recv]};
close $admin_s;

my ($u2,$u2r)=open_ws();
send_json($u2,$u2r,proc_msg());
push @rows, {label=>"unauth_process_after_admin_close", recv=>[@$u2r]};
close $u2;

open my $of, ">", $out_path or die $!;
for my $row (@rows) {
  print $of '{"label":'.jesc($row->{label}).',"recv":['.join(",", map { jesc($_) } @{$row->{recv}})."]}\n";
}
close $of;
