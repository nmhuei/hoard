package Z0;

import java.math.BigInteger;
import java.util.Arrays;

/* JADX INFO: loaded from: classes.dex */
public final class b extends e {
    public final byte[] g;

    public b(long j2) {
        this.g = BigInteger.valueOf(j2).toByteArray();
    }

    @Override // Z0.e
    public final boolean b(e eVar) {
        if (!(eVar instanceof b)) {
            return false;
        }
        return Arrays.equals(this.g, ((b) eVar).g);
    }

    @Override // Z0.e, Z0.c
    public final int hashCode() {
        return P.e.z(this.g);
    }

    public final String toString() {
        return new BigInteger(this.g).toString();
    }

    public b(BigInteger bigInteger) {
        this.g = bigInteger.toByteArray();
    }
}
