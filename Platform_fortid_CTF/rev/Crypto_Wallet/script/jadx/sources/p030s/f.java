package p030s;

/* JADX INFO: loaded from: classes.dex */
public final class f implements Comparable {
    public i g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public final /* synthetic */ g f3013h;

    public f(g gVar) {
        this.f3013h = gVar;
    }

    @Override // java.lang.Comparable
    public final int compareTo(Object obj) {
        return this.g.b - ((i) obj).b;
    }

    public final String toString() {
        String str = "[ ";
        if (this.g != null) {
            for (int i2 = 0; i2 < 9; i2++) {
                str = str + this.g.f3020h[i2] + " ";
            }
        }
        return str + "] " + this.g;
    }
}
