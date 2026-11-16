package Z0;

import java.io.ByteArrayOutputStream;
import java.io.IOException;

/* JADX INFO: loaded from: classes.dex */
public final class g extends e {

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public static final char[] f879h = {'0', '1', '2', '3', '4', '5', '6', '7', '8', '9', 'A', 'B', 'C', 'D', 'E', 'F'};
    public final byte[] g;

    public g(byte[] bArr) {
        if (bArr == null) {
            throw new NullPointerException("'data' cannot be null");
        }
        int length = bArr.length;
        byte[] bArr2 = new byte[length + 1];
        System.arraycopy(bArr, 0, bArr2, 1, length);
        bArr2[0] = (byte) 0;
        this.g = bArr2;
    }

    @Override // Z0.e
    public final boolean b(e eVar) {
        if (!(eVar instanceof g)) {
            return false;
        }
        byte[] bArr = ((g) eVar).g;
        byte[] bArr2 = this.g;
        int length = bArr2.length;
        if (bArr.length != length) {
            return false;
        }
        if (length == 1) {
            return true;
        }
        int i2 = length - 1;
        for (int i3 = 0; i3 < i2; i3++) {
            if (bArr2[i3] != bArr[i3]) {
                return false;
            }
        }
        int i4 = 255 << (bArr2[0] & 255);
        return ((byte) (bArr2[i2] & i4)) == ((byte) (bArr[i2] & i4));
    }

    public final void d(C.g gVar) throws IOException {
        byte[] bArr = this.g;
        int i2 = bArr[0] & 255;
        int length = bArr.length;
        int i3 = length - 1;
        byte b = bArr[i3];
        byte b2 = (byte) ((255 << i2) & b);
        if (b == b2) {
            ((ByteArrayOutputStream) gVar.b).write(3);
            gVar.D(bArr.length);
            ((ByteArrayOutputStream) gVar.b).write(bArr, 0, bArr.length);
            return;
        }
        ((ByteArrayOutputStream) gVar.b).write(3);
        gVar.D(length);
        ((ByteArrayOutputStream) gVar.b).write(bArr, 0, i3);
        ((ByteArrayOutputStream) gVar.b).write(b2);
    }

    @Override // Z0.e, Z0.c
    public final int hashCode() {
        byte[] bArr = this.g;
        if (bArr.length < 2) {
            return 1;
        }
        int i2 = 0;
        int i3 = bArr[0] & 255;
        int length = bArr.length;
        int i4 = length - 1;
        byte b = (byte) ((255 << i3) & bArr[i4]);
        if (bArr != null) {
            i2 = length;
            while (true) {
                i4--;
                if (i4 < 0) {
                    break;
                }
                i2 = (i2 * 257) ^ bArr[i4];
            }
        }
        return (i2 * 257) ^ b;
    }

    public final String toString() {
        try {
            ByteArrayOutputStream byteArrayOutputStream = new ByteArrayOutputStream();
            d(new C.g(14, byteArrayOutputStream));
            byte[] byteArray = byteArrayOutputStream.toByteArray();
            StringBuffer stringBuffer = new StringBuffer((byteArray.length * 2) + 1);
            stringBuffer.append('#');
            for (int i2 = 0; i2 != byteArray.length; i2++) {
                byte b = byteArray[i2];
                char[] cArr = f879h;
                stringBuffer.append(cArr[(b >>> 4) & 15]);
                stringBuffer.append(cArr[b & 15]);
            }
            return stringBuffer.toString();
        } catch (IOException e2) {
            k1.a aVar = new k1.a("Internal error encoding BitString: " + e2.getMessage(), 2);
            aVar.f2861h = e2;
            throw aVar;
        }
    }
}
