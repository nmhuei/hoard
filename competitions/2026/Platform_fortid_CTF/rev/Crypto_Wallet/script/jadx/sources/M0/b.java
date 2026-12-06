package M0;

import java.util.Arrays;

/* JADX INFO: loaded from: classes.dex */
public abstract class b extends A.a {
    public static void A0(int i2, int i3, int i4, int[] iArr, int[] iArr2) {
        T0.c.e(iArr, "<this>");
        T0.c.e(iArr2, "destination");
        System.arraycopy(iArr, i3, iArr2, i2, i4 - i3);
    }

    public static void B0(Object[] objArr, Object[] objArr2, int i2, int i3, int i4) {
        T0.c.e(objArr, "<this>");
        T0.c.e(objArr2, "destination");
        System.arraycopy(objArr, i3, objArr2, i2, i4 - i3);
    }

    public static /* synthetic */ void C0(Object[] objArr, Object[] objArr2, int i2, int i3, int i4) {
        if ((i4 & 4) != 0) {
            i2 = 0;
        }
        B0(objArr, objArr2, 0, i2, i3);
    }

    public static byte[] D0(int i2, int i3, byte[] bArr) {
        A.a.q(i3, bArr.length);
        byte[] bArrCopyOfRange = Arrays.copyOfRange(bArr, i2, i3);
        T0.c.d(bArrCopyOfRange, "copyOfRange(...)");
        return bArrCopyOfRange;
    }

    public static byte[] E0(byte[] bArr, byte[] bArr2) {
        int length = bArr.length;
        int length2 = bArr2.length;
        byte[] bArrCopyOf = Arrays.copyOf(bArr, length + length2);
        System.arraycopy(bArr2, 0, bArrCopyOf, length, length2);
        T0.c.b(bArrCopyOf);
        return bArrCopyOf;
    }
}
