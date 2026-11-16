package androidx.emoji2.text;

import java.nio.ByteBuffer;

/* JADX INFO: loaded from: classes.dex */
public final class u {

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public static final ThreadLocal f1221d = new ThreadLocal();

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final int f1222a;
    public final H0.n b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public volatile int f1223c = 0;

    public u(H0.n nVar, int i2) {
        this.b = nVar;
        this.f1222a = i2;
    }

    public final int a(int i2) {
        Q.a aVarC = c();
        int iA = aVarC.a(16);
        if (iA == 0) {
            return 0;
        }
        ByteBuffer byteBuffer = (ByteBuffer) aVarC.f479d;
        int i3 = iA + aVarC.f477a;
        return byteBuffer.getInt((i2 * 4) + byteBuffer.getInt(i3) + i3 + 4);
    }

    public final int b() {
        Q.a aVarC = c();
        int iA = aVarC.a(16);
        if (iA == 0) {
            return 0;
        }
        int i2 = iA + aVarC.f477a;
        return ((ByteBuffer) aVarC.f479d).getInt(((ByteBuffer) aVarC.f479d).getInt(i2) + i2);
    }

    public final Q.a c() {
        ThreadLocal threadLocal = f1221d;
        Q.a aVar = (Q.a) threadLocal.get();
        if (aVar == null) {
            aVar = new Q.a();
            threadLocal.set(aVar);
        }
        Q.b bVar = (Q.b) this.b.f260a;
        int iA = bVar.a(6);
        if (iA != 0) {
            int i2 = iA + bVar.f477a;
            int i3 = (this.f1222a * 4) + ((ByteBuffer) bVar.f479d).getInt(i2) + i2 + 4;
            int i4 = ((ByteBuffer) bVar.f479d).getInt(i3) + i3;
            ByteBuffer byteBuffer = (ByteBuffer) bVar.f479d;
            aVar.f479d = byteBuffer;
            if (byteBuffer != null) {
                aVar.f477a = i4;
                int i5 = i4 - byteBuffer.getInt(i4);
                aVar.b = i5;
                aVar.f478c = ((ByteBuffer) aVar.f479d).getShort(i5);
            } else {
                aVar.f477a = 0;
                aVar.b = 0;
                aVar.f478c = 0;
            }
        }
        return aVar;
    }

    public final String toString() {
        StringBuilder sb = new StringBuilder();
        sb.append(super.toString());
        sb.append(", id:");
        Q.a aVarC = c();
        int iA = aVarC.a(4);
        sb.append(Integer.toHexString(iA != 0 ? ((ByteBuffer) aVarC.f479d).getInt(iA + aVarC.f477a) : 0));
        sb.append(", codepoints:");
        int iB = b();
        for (int i2 = 0; i2 < iB; i2++) {
            sb.append(Integer.toHexString(a(i2)));
            sb.append(" ");
        }
        return sb.toString();
    }
}
