package p018l0;

import android.view.animation.DecelerateInterpolator;
import android.view.animation.LinearInterpolator;

/* JADX INFO: loaded from: classes.dex */
public abstract class a {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public static final LinearInterpolator f2874a = new LinearInterpolator();
    public static final U.a b = new U.a(U.a.f604d);

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public static final U.a f2875c = new U.a();

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public static final U.a f2876d = new U.a(U.a.f605e);

    static {
        new DecelerateInterpolator();
    }

    public static float a(float f, float f2, float f3) {
        return ((f2 - f) * f3) + f;
    }

    public static float b(float f, float f2, float f3, float f4, float f5) {
        if (f5 <= f3) {
            return f;
        }
        return f5 >= f4 ? f2 : a(f, f2, (f5 - f3) / (f4 - f3));
    }

    public static int c(int i2, int i3, float f) {
        return Math.round(f * (i3 - i2)) + i2;
    }
}
