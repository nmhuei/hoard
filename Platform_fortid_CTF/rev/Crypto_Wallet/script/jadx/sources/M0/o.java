package M0;

/* JADX INFO: loaded from: classes.dex */
public final class o {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final int f506a;
    public final Object b;

    public o(int i2, Object obj) {
        this.f506a = i2;
        this.b = obj;
    }

    public final boolean equals(Object obj) {
        if (this == obj) {
            return true;
        }
        if (!(obj instanceof o)) {
            return false;
        }
        o oVar = (o) obj;
        return this.f506a == oVar.f506a && T0.c.a(this.b, oVar.b);
    }

    public final int hashCode() {
        int iHashCode = Integer.hashCode(this.f506a) * 31;
        Object obj = this.b;
        return iHashCode + (obj == null ? 0 : obj.hashCode());
    }

    public final String toString() {
        return "IndexedValue(index=" + this.f506a + ", value=" + this.b + ')';
    }
}
