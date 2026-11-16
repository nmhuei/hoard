package androidx.activity;

import android.window.BackEvent;

/* JADX INFO: loaded from: classes.dex */
public final class b {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final float f931a;
    public final float b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final float f932c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public final int f933d;

    public b(BackEvent backEvent) {
        T0.c.e(backEvent, "backEvent");
        a aVar = a.f930a;
        float fD = aVar.d(backEvent);
        float fE = aVar.e(backEvent);
        float fB = aVar.b(backEvent);
        int iC = aVar.c(backEvent);
        this.f931a = fD;
        this.b = fE;
        this.f932c = fB;
        this.f933d = iC;
    }

    public final String toString() {
        return "BackEventCompat{touchX=" + this.f931a + ", touchY=" + this.b + ", progress=" + this.f932c + ", swipeEdge=" + this.f933d + '}';
    }
}
