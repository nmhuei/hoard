package p018l0;

import android.animation.TimeInterpolator;

/* JADX INFO: loaded from: classes.dex */
public final class c {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public long f2878a;
    public long b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public TimeInterpolator f2879c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public int f2880d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public int f2881e;

    public final TimeInterpolator a() {
        TimeInterpolator timeInterpolator = this.f2879c;
        return timeInterpolator != null ? timeInterpolator : a.b;
    }

    public final boolean equals(Object obj) {
        if (this == obj) {
            return true;
        }
        if (!(obj instanceof c)) {
            return false;
        }
        c cVar = (c) obj;
        if (this.f2878a == cVar.f2878a && this.b == cVar.b && this.f2880d == cVar.f2880d && this.f2881e == cVar.f2881e) {
            return a().getClass().equals(cVar.a().getClass());
        }
        return false;
    }

    public final int hashCode() {
        long j2 = this.f2878a;
        long j3 = this.b;
        return ((((a().getClass().hashCode() + (((((int) (j2 ^ (j2 >>> 32))) * 31) + ((int) ((j3 >>> 32) ^ j3))) * 31)) * 31) + this.f2880d) * 31) + this.f2881e;
    }

    public final String toString() {
        return "\n" + c.class.getName() + '{' + Integer.toHexString(System.identityHashCode(this)) + " delay: " + this.f2878a + " duration: " + this.b + " interpolator: " + a().getClass() + " repeatCount: " + this.f2880d + " repeatMode: " + this.f2881e + "}\n";
    }
}
