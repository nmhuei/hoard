package p011i;

import android.content.Context;
import android.graphics.Point;
import android.graphics.Rect;
import android.view.Display;
import android.view.Gravity;
import android.view.View;
import android.view.WindowManager;
import com.fortid.cryptowallet.R;

/* JADX INFO: loaded from: classes.dex */
public class w {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final Context f2567a;
    public final m b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final boolean f2568c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public final int f2569d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public View f2570e;
    public boolean g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public x f2571h;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public u f2572i;

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public v f2573j;
    public int f = 8388611;

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public final v f2574k = new v(this);

    public w(int i2, Context context, View view, m mVar, boolean z2) {
        this.f2567a = context;
        this.b = mVar;
        this.f2570e = view;
        this.f2568c = z2;
        this.f2569d = i2;
    }

    public final u a() {
        u d2;
        if (this.f2572i == null) {
            Context context = this.f2567a;
            Display defaultDisplay = ((WindowManager) context.getSystemService("window")).getDefaultDisplay();
            Point point = new Point();
            defaultDisplay.getRealSize(point);
            if (Math.min(point.x, point.y) >= context.getResources().getDimensionPixelSize(R.dimen.abc_cascading_menus_min_smallest_width)) {
                d2 = new g(context, this.f2570e, this.f2569d, this.f2568c);
            } else {
                View view = this.f2570e;
                Context context2 = this.f2567a;
                boolean z2 = this.f2568c;
                d2 = new D(this.f2569d, context2, view, this.b, z2);
            }
            d2.l(this.b);
            d2.r(this.f2574k);
            d2.n(this.f2570e);
            d2.i(this.f2571h);
            d2.o(this.g);
            d2.p(this.f);
            this.f2572i = d2;
        }
        return this.f2572i;
    }

    public final boolean b() {
        u uVar = this.f2572i;
        return uVar != null && uVar.b();
    }

    public void c() {
        this.f2572i = null;
        v vVar = this.f2573j;
        if (vVar != null) {
            vVar.onDismiss();
        }
    }

    public final void d(int i2, int i3, boolean z2, boolean z3) {
        u uVarA = a();
        uVarA.s(z3);
        if (z2) {
            if ((Gravity.getAbsoluteGravity(this.f, this.f2570e.getLayoutDirection()) & 7) == 5) {
                i2 -= this.f2570e.getWidth();
            }
            uVarA.q(i2);
            uVarA.t(i3);
            int i4 = (int) ((this.f2567a.getResources().getDisplayMetrics().density * 48.0f) / 2.0f);
            uVarA.f2565a = new Rect(i2 - i4, i3 - i4, i2 + i4, i3 + i4);
        }
        uVarA.h();
    }
}
