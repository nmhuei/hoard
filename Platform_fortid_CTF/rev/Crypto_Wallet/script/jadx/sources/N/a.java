package N;

/* JADX INFO: loaded from: classes.dex */
public final class a {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public int f509a;
    public int b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public float f510c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public float f511d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public long f512e;
    public long f;
    public long g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public float f513h;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public int f514i;

    public final float a(long j2) {
        long j3 = this.f512e;
        if (j2 < j3) {
            return 0.0f;
        }
        long j4 = this.g;
        if (j4 < 0 || j2 < j4) {
            return d.b((j2 - j3) / this.f509a, 0.0f, 1.0f) * 0.5f;
        }
        float f = this.f513h;
        return (d.b((j2 - j4) / this.f514i, 0.0f, 1.0f) * f) + (1.0f - f);
    }
}
