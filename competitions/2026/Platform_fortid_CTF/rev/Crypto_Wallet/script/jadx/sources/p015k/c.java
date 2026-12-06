package p015k;

import A.a;
import android.content.Context;
import android.content.res.ColorStateList;
import android.graphics.Color;
import android.graphics.drawable.ColorDrawable;
import android.graphics.drawable.Drawable;
import android.os.Build;
import android.util.TypedValue;
import android.view.View;
import p005d0.A;
import p027q.f;
import p027q.g;

/* JADX INFO: loaded from: classes.dex */
public abstract class c {
    public static int d(Context context, int i2, int i3) {
        Integer numValueOf;
        TypedValue typedValueJ0 = a.j0(context, i2);
        if (typedValueJ0 != null) {
            int i4 = typedValueJ0.resourceId;
            numValueOf = Integer.valueOf(i4 != 0 ? context.getColor(i4) : typedValueJ0.data);
        } else {
            numValueOf = null;
        }
        return numValueOf != null ? numValueOf.intValue() : i3;
    }

    public static int e(View view, int i2) {
        Context context = view.getContext();
        TypedValue typedValueN0 = a.n0(view.getContext(), i2, view.getClass().getCanonicalName());
        int i3 = typedValueN0.resourceId;
        return i3 != 0 ? context.getColor(i3) : typedValueN0.data;
    }

    public static ColorStateList f(Drawable drawable) {
        if (drawable instanceof ColorDrawable) {
            return ColorStateList.valueOf(((ColorDrawable) drawable).getColor());
        }
        if (Build.VERSION.SDK_INT < 29 || !A.f(drawable)) {
            return null;
        }
        return A.b(drawable).getColorStateList();
    }

    public static boolean g(int i2) {
        boolean z2;
        if (i2 != 0) {
            ThreadLocal threadLocal = C.a.f43a;
            double[] dArr = (double[]) threadLocal.get();
            if (dArr == null) {
                dArr = new double[3];
                threadLocal.set(dArr);
            }
            int iRed = Color.red(i2);
            int iGreen = Color.green(i2);
            int iBlue = Color.blue(i2);
            if (dArr.length != 3) {
                throw new IllegalArgumentException("outXyz must have a length of 3.");
            }
            double d2 = ((double) iRed) / 255.0d;
            double dPow = d2 < 0.04045d ? d2 / 12.92d : Math.pow((d2 + 0.055d) / 1.055d, 2.4d);
            double d3 = ((double) iGreen) / 255.0d;
            double dPow2 = d3 < 0.04045d ? d3 / 12.92d : Math.pow((d3 + 0.055d) / 1.055d, 2.4d);
            double d4 = ((double) iBlue) / 255.0d;
            double dPow3 = d4 < 0.04045d ? d4 / 12.92d : Math.pow((d4 + 0.055d) / 1.055d, 2.4d);
            z2 = false;
            dArr[0] = ((0.1805d * dPow3) + (0.3576d * dPow2) + (0.4124d * dPow)) * 100.0d;
            double d5 = ((0.0722d * dPow3) + (0.7152d * dPow2) + (0.2126d * dPow)) * 100.0d;
            dArr[1] = d5;
            dArr[2] = ((dPow3 * 0.9505d) + (dPow2 * 0.1192d) + (dPow * 0.0193d)) * 100.0d;
            if (d5 / 100.0d > 0.5d) {
                return true;
            }
        } else {
            z2 = false;
        }
        return z2;
    }

    public static int h(int i2, int i3, float f) {
        return C.a.b(C.a.d(i3, Math.round(Color.alpha(i3) * f)), i2);
    }

    public abstract boolean a(g gVar, p027q.c cVar);

    public abstract boolean b(g gVar, Object obj, Object obj2);

    public abstract boolean c(g gVar, f fVar, f fVar2);

    public abstract void i(f fVar, f fVar2);

    public abstract void j(f fVar, Thread thread);
}
