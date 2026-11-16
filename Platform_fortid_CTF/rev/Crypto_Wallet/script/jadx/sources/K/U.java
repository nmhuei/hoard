package K;

import android.view.animation.Interpolator;

/* JADX INFO: loaded from: classes.dex */
public abstract class U {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final int f418a;
    public float b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final Interpolator f419c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public final long f420d;

    public U(int i2, Interpolator interpolator, long j2) {
        this.f418a = i2;
        this.f419c = interpolator;
        this.f420d = j2;
    }

    public long a() {
        return this.f420d;
    }

    public float b() {
        Interpolator interpolator = this.f419c;
        return interpolator != null ? interpolator.getInterpolation(this.b) : this.b;
    }

    public int c() {
        return this.f418a;
    }

    public void d(float f) {
        this.b = f;
    }
}
