package p005d0;

import P.e;
import android.graphics.Matrix;
import android.os.Build;
import android.view.View;

/* JADX INFO: loaded from: classes.dex */
public class C extends e {
    public static boolean g = true;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public static boolean f2000h = true;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public static boolean f2001i = true;

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public static boolean f2002j = true;

    @Override // P.e
    public void V(View view, int i2) {
        if (Build.VERSION.SDK_INT == 28) {
            super.V(view, i2);
        } else if (f2002j) {
            try {
                B.a(view, i2);
            } catch (NoSuchMethodError unused) {
                f2002j = false;
            }
        }
    }

    public void Z(View view, int i2, int i3, int i4, int i5) {
        if (f2001i) {
            try {
                z.a(view, i2, i3, i4, i5);
            } catch (NoSuchMethodError unused) {
                f2001i = false;
            }
        }
    }

    public void a0(View view, Matrix matrix) {
        if (g) {
            try {
                y.b(view, matrix);
            } catch (NoSuchMethodError unused) {
                g = false;
            }
        }
    }

    public void b0(View view, Matrix matrix) {
        if (f2000h) {
            try {
                y.c(view, matrix);
            } catch (NoSuchMethodError unused) {
                f2000h = false;
            }
        }
    }
}
