package L0;

import java.io.Serializable;

/* JADX INFO: loaded from: classes.dex */
public final class a implements Serializable {
    public final Object g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public final Object f495h;

    public a(Object obj, Object obj2) {
        this.g = obj;
        this.f495h = obj2;
    }

    public final boolean equals(Object obj) {
        if (this == obj) {
            return true;
        }
        if (!(obj instanceof a)) {
            return false;
        }
        a aVar = (a) obj;
        return T0.c.a(this.g, aVar.g) && T0.c.a(this.f495h, aVar.f495h);
    }

    public final int hashCode() {
        Object obj = this.g;
        int iHashCode = (obj == null ? 0 : obj.hashCode()) * 31;
        Object obj2 = this.f495h;
        return iHashCode + (obj2 != null ? obj2.hashCode() : 0);
    }

    public final String toString() {
        return "(" + this.g + ", " + this.f495h + ')';
    }
}
