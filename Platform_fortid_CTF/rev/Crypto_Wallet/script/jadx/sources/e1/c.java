package e1;

import P.e;
import java.util.Arrays;

/* JADX INFO: loaded from: classes.dex */
public final class c {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final byte[] f2310a;
    public final int b;

    public c(byte[] bArr, int i2) {
        this.f2310a = e.i(bArr);
        this.b = i2;
    }

    public final boolean equals(Object obj) {
        if (!(obj instanceof c)) {
            return false;
        }
        c cVar = (c) obj;
        if (cVar.b != this.b) {
            return false;
        }
        return Arrays.equals(this.f2310a, cVar.f2310a);
    }

    public final int hashCode() {
        return e.z(this.f2310a) ^ this.b;
    }
}
