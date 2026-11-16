package Z0;

import java.io.ByteArrayOutputStream;
import java.util.Arrays;

/* JADX INFO: loaded from: classes.dex */
public final class h extends e {
    public final byte[] g;

    public h(byte[] bArr) {
        if (bArr == null) {
            throw new NullPointerException("'string' cannot be null");
        }
        this.g = bArr;
    }

    @Override // Z0.e
    public final boolean b(e eVar) {
        if (!(eVar instanceof h)) {
            return false;
        }
        return Arrays.equals(this.g, ((h) eVar).g);
    }

    @Override // Z0.e, Z0.c
    public final int hashCode() {
        return P.e.z(this.g);
    }

    public final String toString() {
        StringBuilder sb = new StringBuilder("#");
        B.i iVar = k1.b.f2862a;
        byte[] bArr = this.g;
        int length = bArr.length;
        ByteArrayOutputStream byteArrayOutputStream = new ByteArrayOutputStream();
        try {
            B.i iVar2 = k1.b.f2862a;
            iVar2.getClass();
            if (length >= 0) {
                byte[] bArr2 = new byte[72];
                int i2 = 0;
                while (length > 0) {
                    int iMin = Math.min(36, length);
                    int i3 = i2 + iMin;
                    int i4 = 0;
                    while (i2 < i3) {
                        int i5 = i2 + 1;
                        byte b = bArr[i2];
                        int i6 = i4 + 1;
                        byte[] bArr3 = (byte[]) iVar2.b;
                        bArr2[i4] = bArr3[(b & 255) >>> 4];
                        i4 += 2;
                        bArr2[i6] = bArr3[b & 15];
                        i2 = i5;
                    }
                    byteArrayOutputStream.write(bArr2, 0, i4);
                    length -= iMin;
                    i2 = i3;
                }
            }
            byte[] byteArray = byteArrayOutputStream.toByteArray();
            int i7 = j1.e.f2831a;
            int length2 = byteArray.length;
            char[] cArr = new char[length2];
            for (int i8 = 0; i8 != length2; i8++) {
                cArr[i8] = (char) (byteArray[i8] & 255);
            }
            sb.append(new String(cArr));
            return sb.toString();
        } catch (Exception e2) {
            k1.a aVar = new k1.a("exception encoding Hex string: " + e2.getMessage(), 1);
            aVar.f2861h = e2;
            throw aVar;
        }
    }
}
