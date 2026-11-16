package K;

import android.os.Build;
import android.view.animation.Interpolator;

/* JADX INFO: loaded from: classes.dex */
public final class V {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public U f421a;

    public V(int i2, Interpolator interpolator, long j2) {
        if (Build.VERSION.SDK_INT >= 30) {
            this.f421a = new T(Q.i(i2, interpolator, j2));
        } else {
            this.f421a = new P(i2, interpolator, j2);
        }
    }
}
