package L0;

import java.io.Serializable;

/* JADX INFO: loaded from: classes.dex */
public final class b implements Serializable {
    public final Throwable g;

    public b(Throwable th) {
        this.g = th;
    }

    public final boolean equals(Object obj) {
        if (obj instanceof b) {
            if (T0.c.a(this.g, ((b) obj).g)) {
                return true;
            }
        }
        return false;
    }

    public final int hashCode() {
        return this.g.hashCode();
    }

    public final String toString() {
        return "Failure(" + this.g + ')';
    }
}
