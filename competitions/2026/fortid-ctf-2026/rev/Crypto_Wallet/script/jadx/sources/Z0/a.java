package Z0;

/* JADX INFO: loaded from: classes.dex */
public final class a {

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public static final c[] f875d = new c[0];

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public c[] f876a;
    public int b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public boolean f877c;

    public a(int i2) {
        if (i2 < 0) {
            throw new IllegalArgumentException("'initialCapacity' must not be negative");
        }
        this.f876a = i2 == 0 ? f875d : new c[i2];
        this.b = 0;
        this.f877c = false;
    }

    public final void a(c cVar) {
        if (cVar == null) {
            throw new NullPointerException("'element' cannot be null");
        }
        c[] cVarArr = this.f876a;
        int length = cVarArr.length;
        int i2 = this.b + 1;
        if (this.f877c | (i2 > length)) {
            c[] cVarArr2 = new c[Math.max(cVarArr.length, (i2 >> 1) + i2)];
            System.arraycopy(this.f876a, 0, cVarArr2, 0, this.b);
            this.f876a = cVarArr2;
            this.f877c = false;
        }
        this.f876a[this.b] = cVar;
        this.b = i2;
    }
}
