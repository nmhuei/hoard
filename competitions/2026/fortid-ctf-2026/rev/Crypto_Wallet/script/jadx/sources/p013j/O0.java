package p013j;

/* JADX INFO: loaded from: classes.dex */
public final class O0 {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public int f2649a;
    public int b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public int f2650c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public int f2651d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public int f2652e;
    public int f;
    public boolean g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public boolean f2653h;

    public final void a(int i2, int i3) {
        this.f2650c = i2;
        this.f2651d = i3;
        this.f2653h = true;
        if (this.g) {
            if (i3 != Integer.MIN_VALUE) {
                this.f2649a = i3;
            }
            if (i2 != Integer.MIN_VALUE) {
                this.b = i2;
                return;
            }
            return;
        }
        if (i2 != Integer.MIN_VALUE) {
            this.f2649a = i2;
        }
        if (i3 != Integer.MIN_VALUE) {
            this.b = i3;
        }
    }
}
