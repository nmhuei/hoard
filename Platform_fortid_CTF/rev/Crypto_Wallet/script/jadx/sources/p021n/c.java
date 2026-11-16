package p021n;

import android.graphics.drawable.Drawable;

/* JADX INFO: loaded from: classes.dex */
public abstract class c extends Drawable {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public static final double f2896a = Math.cos(Math.toRadians(45.0d));

    public static float a(float f, float f2, boolean z2) {
        if (!z2) {
            return f;
        }
        return (float) (((1.0d - f2896a) * ((double) f2)) + ((double) f));
    }

    public static float b(float f, float f2, boolean z2) {
        if (!z2) {
            return f * 1.5f;
        }
        return (float) (((1.0d - f2896a) * ((double) f2)) + ((double) (f * 1.5f)));
    }
}
