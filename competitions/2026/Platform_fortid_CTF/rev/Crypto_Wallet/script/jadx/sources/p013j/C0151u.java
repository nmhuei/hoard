package p013j;

import android.content.Context;
import android.content.res.ColorStateList;
import android.graphics.PorterDuff;
import android.graphics.PorterDuffColorFilter;
import android.graphics.drawable.Drawable;
import android.graphics.drawable.LayerDrawable;
import android.util.Log;

/* JADX INFO: renamed from: j.u, reason: case insensitive filesystem */
/* JADX INFO: loaded from: classes.dex */
public final class C0151u {
    public static final PorterDuff.Mode b = PorterDuff.Mode.SRC_IN;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public static C0151u f2793c;

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public M0 f2794a;

    public static synchronized C0151u a() {
        try {
            if (f2793c == null) {
                d();
            }
        } catch (Throwable th) {
            throw th;
        }
        return f2793c;
    }

    public static synchronized PorterDuffColorFilter c(int i2, PorterDuff.Mode mode) {
        return M0.e(i2, mode);
    }

    public static synchronized void d() {
        if (f2793c == null) {
            C0151u c0151u = new C0151u();
            f2793c = c0151u;
            c0151u.f2794a = M0.b();
            M0 m1 = f2793c.f2794a;
            C0149t c0149t = new C0149t();
            synchronized (m1) {
                m1.f2644e = c0149t;
            }
        }
    }

    public static void e(Drawable drawable, T0 t1, int[] iArr) {
        PorterDuff.Mode mode = M0.f;
        int[] state = drawable.getState();
        if (drawable.mutate() != drawable) {
            Log.d("ResourceManagerInternal", "Mutated drawable is not the same instance as the input.");
            return;
        }
        if ((drawable instanceof LayerDrawable) && drawable.isStateful()) {
            drawable.setState(new int[0]);
            drawable.setState(state);
        }
        boolean z2 = t1.f2671d;
        if (!z2 && !t1.f2670c) {
            drawable.clearColorFilter();
            return;
        }
        PorterDuffColorFilter porterDuffColorFilterE = null;
        ColorStateList colorStateList = z2 ? t1.f2669a : null;
        PorterDuff.Mode mode2 = t1.f2670c ? t1.b : M0.f;
        if (colorStateList != null && mode2 != null) {
            porterDuffColorFilterE = M0.e(colorStateList.getColorForState(iArr, 0), mode2);
        }
        drawable.setColorFilter(porterDuffColorFilterE);
    }

    public final synchronized Drawable b(Context context, int i2) {
        return this.f2794a.c(context, i2);
    }
}
