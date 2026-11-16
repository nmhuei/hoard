package Z0;

import java.io.ByteArrayOutputStream;
import java.math.BigInteger;
import java.util.concurrent.ConcurrentHashMap;

/* JADX INFO: loaded from: classes.dex */
public abstract class f extends e {
    public static final /* synthetic */ int g = 0;

    static {
        new ConcurrentHashMap();
    }

    public static boolean d(String str, int i2) {
        int length = str.length();
        int i3 = 0;
        while (true) {
            int i4 = length - 1;
            if (i4 < i2) {
                return i3 != 0 && (i3 <= 1 || str.charAt(length) != '0');
            }
            char cCharAt = str.charAt(i4);
            if (cCharAt == '.') {
                if (i3 == 0 || (i3 > 1 && str.charAt(length) == '0')) {
                    return false;
                }
                i3 = 0;
            } else {
                if ('0' > cCharAt || cCharAt > '9') {
                    return false;
                }
                i3++;
            }
            length = i4;
        }
    }

    public static void e(ByteArrayOutputStream byteArrayOutputStream, long j2) {
        byte[] bArr = new byte[9];
        int i2 = 8;
        bArr[8] = (byte) (((int) j2) & 127);
        while (j2 >= 128) {
            j2 >>= 7;
            i2--;
            bArr[i2] = (byte) (((int) j2) | 128);
        }
        byteArrayOutputStream.write(bArr, i2, 9 - i2);
    }

    public static void f(ByteArrayOutputStream byteArrayOutputStream, BigInteger bigInteger) {
        int iBitLength = (bigInteger.bitLength() + 6) / 7;
        if (iBitLength == 0) {
            byteArrayOutputStream.write(0);
            return;
        }
        byte[] bArr = new byte[iBitLength];
        int i2 = iBitLength - 1;
        for (int i3 = i2; i3 >= 0; i3--) {
            bArr[i3] = (byte) (bigInteger.intValue() | 128);
            bigInteger = bigInteger.shiftRight(7);
        }
        bArr[i2] = (byte) (bArr[i2] & 127);
        byteArrayOutputStream.write(bArr, 0, iBitLength);
    }
}
