package C;

import android.graphics.Insets;

/* JADX INFO: loaded from: classes.dex */
public final class d {

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public static final d f44e = new d(0, 0, 0, 0);

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final int f45a;
    public final int b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final int f46c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public final int f47d;

    public d(int i2, int i3, int i4, int i5) {
        this.f45a = i2;
        this.b = i3;
        this.f46c = i4;
        this.f47d = i5;
    }

    public static d a(d dVar, d dVar2) {
        return b(Math.max(dVar.f45a, dVar2.f45a), Math.max(dVar.b, dVar2.b), Math.max(dVar.f46c, dVar2.f46c), Math.max(dVar.f47d, dVar2.f47d));
    }

    public static d b(int i2, int i3, int i4, int i5) {
        return (i2 == 0 && i3 == 0 && i4 == 0 && i5 == 0) ? f44e : new d(i2, i3, i4, i5);
    }

    public static d c(Insets insets) {
        return b(insets.left, insets.top, insets.right, insets.bottom);
    }

    public final Insets d() {
        return c.a(this.f45a, this.b, this.f46c, this.f47d);
    }

    public final boolean equals(Object obj) {
        if (this == obj) {
            return true;
        }
        if (obj == null || d.class != obj.getClass()) {
            return false;
        }
        d dVar = (d) obj;
        return this.f47d == dVar.f47d && this.f45a == dVar.f45a && this.f46c == dVar.f46c && this.b == dVar.b;
    }

    public final int hashCode() {
        return (((((this.f45a * 31) + this.b) * 31) + this.f46c) * 31) + this.f47d;
    }

    public final String toString() {
        return "Insets{left=" + this.f45a + ", top=" + this.b + ", right=" + this.f46c + ", bottom=" + this.f47d + '}';
    }
}
