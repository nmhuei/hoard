package K;

import android.view.WindowInsetsAnimation;

/* JADX INFO: loaded from: classes.dex */
public final class T extends U {

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public final WindowInsetsAnimation f417e;

    public T(WindowInsetsAnimation windowInsetsAnimation) {
        super(0, null, 0L);
        this.f417e = windowInsetsAnimation;
    }

    @Override // K.U
    public final long a() {
        return this.f417e.getDurationMillis();
    }

    @Override // K.U
    public final float b() {
        return this.f417e.getInterpolatedFraction();
    }

    @Override // K.U
    public final int c() {
        return this.f417e.getTypeMask();
    }

    @Override // K.U
    public final void d(float f) {
        this.f417e.setFraction(f);
    }
}
