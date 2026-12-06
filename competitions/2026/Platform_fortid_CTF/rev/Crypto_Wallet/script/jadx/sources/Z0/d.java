package Z0;

import java.io.ByteArrayOutputStream;
import java.math.BigInteger;
import java.util.Arrays;
import java.util.concurrent.ConcurrentHashMap;

/* JADX INFO: loaded from: classes.dex */
public final class d extends e {
    public final byte[] g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public String f878h;

    static {
        new ConcurrentHashMap();
    }

    public d(String str) {
        char cCharAt;
        String strSubstring;
        int i2;
        String strSubstring2;
        String strSubstring3;
        if (str.length() > 16385) {
            throw new IllegalArgumentException("exceeded OID contents length limit");
        }
        if (str.length() < 3 || str.charAt(1) != '.' || (cCharAt = str.charAt(0)) < '0' || cCharAt > '2' || !f.d(str, 2) || !(cCharAt == '2' || str.length() == 3 || str.charAt(3) == '.' || ((str.length() == 4 || str.charAt(4) == '.') && str.charAt(2) < '4'))) {
            throw new IllegalArgumentException("string " + str + " not a valid OID");
        }
        ByteArrayOutputStream byteArrayOutputStream = new ByteArrayOutputStream();
        int iIndexOf = str.indexOf(46, 0);
        if (iIndexOf == -1) {
            strSubstring = str.substring(0);
            i2 = -1;
        } else {
            strSubstring = str.substring(0, iIndexOf);
            i2 = iIndexOf + 1;
        }
        int i3 = Integer.parseInt(strSubstring) * 40;
        if (i2 == -1) {
            strSubstring2 = null;
        } else {
            int iIndexOf2 = str.indexOf(46, i2);
            if (iIndexOf2 == -1) {
                strSubstring2 = str.substring(i2);
                i2 = -1;
            } else {
                String strSubstring4 = str.substring(i2, iIndexOf2);
                i2 = 1 + iIndexOf2;
                strSubstring2 = strSubstring4;
            }
        }
        if (strSubstring2.length() <= 18) {
            f.e(byteArrayOutputStream, Long.parseLong(strSubstring2) + ((long) i3));
        } else {
            f.f(byteArrayOutputStream, new BigInteger(strSubstring2).add(BigInteger.valueOf(i3)));
        }
        while (i2 != -1) {
            if (i2 == -1) {
                strSubstring3 = null;
            } else {
                int iIndexOf3 = str.indexOf(46, i2);
                if (iIndexOf3 == -1) {
                    strSubstring3 = str.substring(i2);
                    i2 = -1;
                } else {
                    String strSubstring5 = str.substring(i2, iIndexOf3);
                    i2 = iIndexOf3 + 1;
                    strSubstring3 = strSubstring5;
                }
            }
            if (strSubstring3.length() <= 18) {
                f.e(byteArrayOutputStream, Long.parseLong(strSubstring3));
            } else {
                f.f(byteArrayOutputStream, new BigInteger(strSubstring3));
            }
        }
        byte[] byteArray = byteArrayOutputStream.toByteArray();
        if (byteArray.length > 4096) {
            throw new IllegalArgumentException("exceeded OID contents length limit");
        }
        this.g = byteArray;
        this.f878h = str;
    }

    public static String f(byte[] bArr) {
        StringBuilder sb = new StringBuilder();
        boolean z2 = true;
        BigInteger bigIntegerShiftLeft = null;
        long j2 = 0;
        for (int i2 = 0; i2 != bArr.length; i2++) {
            byte b = bArr[i2];
            if (j2 <= 72057594037927808L) {
                long j3 = j2 + ((long) (b & 127));
                if ((b & 128) == 0) {
                    if (z2) {
                        if (j3 < 40) {
                            sb.append('0');
                        } else if (j3 < 80) {
                            sb.append('1');
                            j3 -= 40;
                        } else {
                            sb.append('2');
                            j3 -= 80;
                        }
                        z2 = false;
                    }
                    sb.append('.');
                    sb.append(j3);
                    j2 = 0;
                } else {
                    j2 = j3 << 7;
                }
            } else {
                if (bigIntegerShiftLeft == null) {
                    bigIntegerShiftLeft = BigInteger.valueOf(j2);
                }
                BigInteger bigIntegerOr = bigIntegerShiftLeft.or(BigInteger.valueOf(b & 127));
                if ((b & 128) == 0) {
                    if (z2) {
                        sb.append('2');
                        bigIntegerOr = bigIntegerOr.subtract(BigInteger.valueOf(80L));
                        z2 = false;
                    }
                    sb.append('.');
                    sb.append(bigIntegerOr);
                    bigIntegerShiftLeft = null;
                    j2 = 0;
                } else {
                    bigIntegerShiftLeft = bigIntegerOr.shiftLeft(7);
                }
            }
        }
        return sb.toString();
    }

    @Override // Z0.e
    public final boolean b(e eVar) {
        if (this == eVar) {
            return true;
        }
        if (!(eVar instanceof d)) {
            return false;
        }
        return Arrays.equals(this.g, ((d) eVar).g);
    }

    public final d d(String str) {
        String strSubstring;
        int i2 = f.g;
        if (str.length() > 16383) {
            throw new IllegalArgumentException("exceeded relative OID contents length limit");
        }
        if (!f.d(str, 0)) {
            throw new IllegalArgumentException("string " + str + " not a valid relative OID");
        }
        ByteArrayOutputStream byteArrayOutputStream = new ByteArrayOutputStream();
        int i3 = 0;
        while (i3 != -1) {
            if (i3 == -1) {
                strSubstring = null;
            } else {
                int iIndexOf = str.indexOf(46, i3);
                if (iIndexOf == -1) {
                    strSubstring = str.substring(i3);
                    i3 = -1;
                } else {
                    strSubstring = str.substring(i3, iIndexOf);
                    i3 = iIndexOf + 1;
                }
            }
            if (strSubstring.length() <= 18) {
                f.e(byteArrayOutputStream, Long.parseLong(strSubstring));
            } else {
                f.f(byteArrayOutputStream, new BigInteger(strSubstring));
            }
        }
        byte[] byteArray = byteArrayOutputStream.toByteArray();
        byte[] bArr = this.g;
        if (bArr.length + byteArray.length > 4096) {
            throw new IllegalArgumentException("exceeded OID contents length limit");
        }
        byte[] bArr2 = new byte[bArr.length + byteArray.length];
        System.arraycopy(bArr, 0, bArr2, 0, bArr.length);
        System.arraycopy(byteArray, 0, bArr2, bArr.length, byteArray.length);
        return new d(bArr2, e() + "." + str);
    }

    public final synchronized String e() {
        try {
            if (this.f878h == null) {
                this.f878h = f(this.g);
            }
        } catch (Throwable th) {
            throw th;
        }
        return this.f878h;
    }

    @Override // Z0.e, Z0.c
    public final int hashCode() {
        return P.e.z(this.g);
    }

    public final String toString() {
        return e();
    }

    public d(byte[] bArr, String str) {
        this.g = bArr;
        this.f878h = str;
    }
}
