package Z;

/* JADX INFO: renamed from: Z.a, reason: case insensitive filesystem */
/* JADX INFO: loaded from: classes.dex */
public final class C0034a {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public int f703a;
    public int b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public int f704c;

    public final boolean equals(Object obj) {
        if (this == obj) {
            return true;
        }
        if (obj == null || C0034a.class != obj.getClass()) {
            return false;
        }
        C0034a c0034a = (C0034a) obj;
        int i2 = this.f703a;
        if (i2 != c0034a.f703a) {
            return false;
        }
        if (i2 == 8 && Math.abs(this.f704c - this.b) == 1 && this.f704c == c0034a.b && this.b == c0034a.f704c) {
            return true;
        }
        return this.f704c == c0034a.f704c && this.b == c0034a.b;
    }

    public final int hashCode() {
        return (((this.f703a * 31) + this.b) * 31) + this.f704c;
    }

    public final String toString() {
        String str;
        StringBuilder sb = new StringBuilder();
        sb.append(Integer.toHexString(System.identityHashCode(this)));
        sb.append("[");
        int i2 = this.f703a;
        if (i2 == 1) {
            str = "add";
        } else if (i2 == 2) {
            str = "rm";
        } else if (i2 != 4) {
            str = i2 != 8 ? "??" : "mv";
        } else {
            str = "up";
        }
        sb.append(str);
        sb.append(",s:");
        sb.append(this.b);
        sb.append("c:");
        sb.append(this.f704c);
        sb.append(",p:null]");
        return sb.toString();
    }
}
