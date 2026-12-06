
use strict; use warnings; use IO::Socket::INET; use IO::Socket::UNIX;
my ($names_path,$out_path,$secret,$sock_path)=($ENV{"NAMES"},$ENV{"OUT"},$ENV{"SECRET"},$ENV{"SOCK"});
my $pname="ucollide;printf UCOLLIDE>&4;.png";
sub jesc{my($s)=@_;$s="" unless defined$s;$s=~s/\\/\\\\/g;$s=~s/"/\\"/g;$s=~s/\r/\\r/g;$s=~s/\n/\\n/g;return '"'.$s.'"';}
sub sign_name{
  my($name)=@_; my $body='{"username":'.jesc($name).',"role":"admin"}';
  for my $try(1..30){
    my $s=IO::Socket::INET->new(PeerAddr=>"127.0.0.1",PeerPort=>9100,Proto=>"tcp",Timeout=>4);
    if($s){print $s "POST /sign-token HTTP/1.1\r\nHost: x\r\nContent-Type: application/json\r\nContent-Length: ".length($body)."\r\nx-whcms-internal: $secret\r\nConnection: close\r\n\r\n$body"; local $/; my $raw=<$s>; close $s; my($status)=$raw=~m{^HTTP/\S+\s+(\d+)}; my($tok)=$raw=~/"token"\s*:\s*"([^"]+)"/; return ($status||0,$tok||"");}
    select undef,undef,undef,0.1;
  }
  return (0,"");
}
sub recv_exact{my($s,$n)=@_;my$buf="";while(length($buf)<$n){my$tmp="";my$r=sysread($s,$tmp,$n-length($buf));return undef unless$r;$buf.=$tmp;}return$buf;}
sub recv_frame{
  my($s)=@_; eval{local$SIG{ALRM}=sub{die"timeout\n"};alarm 1;my$h=recv_exact($s,2);alarm 0;return undef unless defined$h;my($b1,$b2)=unpack("CC",$h);my$n=$b2&0x7f;if($n==126){$n=unpack("n",recv_exact($s,2));}elsif($n==127){my@q=unpack("NN",recv_exact($s,8));$n=$q[0]*4294967296+$q[1];}my$mask=($b2&0x80)?recv_exact($s,4):"";my$data=recv_exact($s,$n);return undef unless defined$data;if($mask){my$out="";for my$i(0..length($data)-1){$out.=chr(ord(substr($data,$i,1))^ord(substr($mask,$i%4,1)));}$data=$out;}return$data;}||undef;
}
sub frame_text{my($txt)=@_;my$mask="User";my$n=length($txt);my$hdr=$n<126?pack("CC",0x81,0x80|$n):pack("CCn",0x81,0x80|126,$n);my$m="";for my$i(0..$n-1){$m.=chr(ord(substr($txt,$i,1))^ord(substr($mask,$i%4,1)));}return$hdr.$mask.$m;}
sub ws_test{
  my($tok)=@_; my$s=IO::Socket::UNIX->new(Type=>SOCK_STREAM(),Peer=>$sock_path) or die"ws"; print $s "GET /ws HTTP/1.1\r\nHost: x\r\nUpgrade: websocket\r\nConnection: Upgrade\r\nSec-WebSocket-Key: dGhlIHNhbXBsZSBub25jZQ==\r\nSec-WebSocket-Version: 13\r\n\r\n"; my$hs="";while($hs!~/\r\n\r\n/){my$tmp="";sysread($s,$tmp,1024);$hs.=$tmp;}my@recv=();my$r=recv_frame($s);push@recv,$r if defined$r;for my$msg('{"type":"auth","token":'.jesc($tok).'}','{"type":"process","name":'.jesc($pname).'}'){print $s frame_text($msg);while(defined(my$g=recv_frame($s))){push@recv,$g;}}close$s;return@recv;
}
open my$nf,"<",$names_path or die$!;my@names=map{chomp;$_}<$nf>;close$nf;open my$of,">",$out_path or die$!;
for my$name(@names){eval{my($status,$tok)=sign_name($name);my@recv=$tok?ws_test($tok):();print $of '{"username":'.jesc($name).',"sign_status":'.int($status).',"signed":'.($tok?"true":"false").',"recv":['.join(",",map{jesc($_)}@recv)."]}\n";}or do{print $of '{"username":'.jesc($name).',"error":'.jesc($@)."}\n";};select undef,undef,undef,0.01;}
close$of;
