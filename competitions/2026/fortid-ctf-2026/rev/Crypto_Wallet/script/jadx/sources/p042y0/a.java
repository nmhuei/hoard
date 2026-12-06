package p042y0;

import android.content.Context;
import com.fortid.cryptowallet.R;
import p015k.c;

/* JADX INFO: loaded from: classes.dex */
public final class a {
    public static final int f = (int) Math.round(5.1000000000000005d);

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final boolean f3488a;
    public final int b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final int f3489c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public final int f3490d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public final float f3491e;

    public a(Context context) {
        boolean zK0 = A.a.k0(context, R.attr.elevationOverlayEnabled, false);
        int iD = c.d(context, R.attr.elevationOverlayColor, 0);
        int iD2 = c.d(context, R.attr.elevationOverlayAccentColor, 0);
        int iD3 = c.d(context, R.attr.colorSurface, 0);
        float f2 = context.getResources().getDisplayMetrics().density;
        this.f3488a = zK0;
        this.b = iD;
        this.f3489c = iD2;
        this.f3490d = iD3;
        this.f3491e = f2;
    }
}
