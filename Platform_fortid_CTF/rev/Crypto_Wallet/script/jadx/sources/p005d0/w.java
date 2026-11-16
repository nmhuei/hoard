package p005d0;

import android.graphics.Rect;
import android.os.Build;
import android.view.View;

/* JADX INFO: loaded from: classes.dex */
public abstract class w {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public static final C f2073a;
    public static final C0091b b;

    static {
        if (Build.VERSION.SDK_INT >= 29) {
            f2073a = new D();
        } else {
            f2073a = new C();
        }
        b = new C0091b(Float.class, "translationAlpha", 5);
        new C0091b(Rect.class, "clipBounds", 6);
    }

    public static void a(View view, int i2, int i3, int i4, int i5) {
        f2073a.Z(view, i2, i3, i4, i5);
    }

    public static void b(View view, int i2) {
        f2073a.V(view, i2);
    }
}
