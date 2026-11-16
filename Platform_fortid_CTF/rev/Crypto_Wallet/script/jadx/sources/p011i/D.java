package p011i;

import I0.q;
import android.content.Context;
import android.content.res.Resources;
import android.graphics.Rect;
import android.view.Gravity;
import android.view.KeyEvent;
import android.view.LayoutInflater;
import android.view.View;
import android.view.ViewGroup;
import android.view.ViewTreeObserver;
import android.widget.FrameLayout;
import android.widget.PopupWindow;
import android.widget.TextView;
import com.fortid.cryptowallet.R;
import p013j.C0148s0;
import p013j.K0;

/* JADX INFO: loaded from: classes.dex */
public final class D extends u implements PopupWindow.OnDismissListener, View.OnKeyListener {
    public final Context b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final m f2438c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public final j f2439d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public final boolean f2440e;
    public final int f;
    public final int g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public final K0 f2441h;

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public v f2444k;

    /* JADX INFO: renamed from: l, reason: collision with root package name */
    public View f2445l;

    /* JADX INFO: renamed from: m, reason: collision with root package name */
    public View f2446m;

    /* JADX INFO: renamed from: n, reason: collision with root package name */
    public x f2447n;

    /* JADX INFO: renamed from: o, reason: collision with root package name */
    public ViewTreeObserver f2448o;

    /* JADX INFO: renamed from: p, reason: collision with root package name */
    public boolean f2449p;

    /* JADX INFO: renamed from: q, reason: collision with root package name */
    public boolean f2450q;

    /* JADX INFO: renamed from: r, reason: collision with root package name */
    public int f2451r;

    /* JADX INFO: renamed from: t, reason: collision with root package name */
    public boolean f2453t;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public final ViewTreeObserverOnGlobalLayoutListenerC0110d f2442i = new ViewTreeObserverOnGlobalLayoutListenerC0110d(1, this);

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public final q f2443j = new q(3, this);

    /* JADX INFO: renamed from: s, reason: collision with root package name */
    public int f2452s = 0;

    public D(int i2, Context context, View view, m mVar, boolean z2) {
        this.b = context;
        this.f2438c = mVar;
        this.f2440e = z2;
        this.f2439d = new j(mVar, LayoutInflater.from(context), z2, R.layout.abc_popup_menu_item_layout);
        this.g = i2;
        Resources resources = context.getResources();
        this.f = Math.max(resources.getDisplayMetrics().widthPixels / 2, resources.getDimensionPixelSize(R.dimen.abc_config_prefDialogWidth));
        this.f2445l = view;
        this.f2441h = new K0(context, null, i2);
        mVar.b(this, context);
    }

    @Override // p011i.y
    public final void a(m mVar, boolean z2) {
        if (mVar != this.f2438c) {
            return;
        }
        dismiss();
        x xVar = this.f2447n;
        if (xVar != null) {
            xVar.a(mVar, z2);
        }
    }

    @Override // p011i.C
    public final boolean b() {
        return !this.f2449p && this.f2441h.f2621z.isShowing();
    }

    @Override // p011i.y
    public final void c() {
        this.f2450q = false;
        j jVar = this.f2439d;
        if (jVar != null) {
            jVar.notifyDataSetChanged();
        }
    }

    @Override // p011i.C
    public final void dismiss() {
        if (b()) {
            this.f2441h.dismiss();
        }
    }

    @Override // p011i.C
    public final C0148s0 e() {
        return this.f2441h.f2600c;
    }

    @Override // p011i.y
    public final boolean f() {
        return false;
    }

    @Override // p011i.C
    public final void h() {
        View view;
        if (b()) {
            return;
        }
        if (this.f2449p || (view = this.f2445l) == null) {
            throw new IllegalStateException("StandardMenuPopup cannot be used without an anchor");
        }
        this.f2446m = view;
        K0 k2 = this.f2441h;
        k2.f2621z.setOnDismissListener(this);
        k2.f2611p = this;
        k2.f2620y = true;
        k2.f2621z.setFocusable(true);
        View view2 = this.f2446m;
        boolean z2 = this.f2448o == null;
        ViewTreeObserver viewTreeObserver = view2.getViewTreeObserver();
        this.f2448o = viewTreeObserver;
        if (z2) {
            viewTreeObserver.addOnGlobalLayoutListener(this.f2442i);
        }
        view2.addOnAttachStateChangeListener(this.f2443j);
        k2.f2610o = view2;
        k2.f2607l = this.f2452s;
        boolean z3 = this.f2450q;
        Context context = this.b;
        j jVar = this.f2439d;
        if (!z3) {
            this.f2451r = u.m(jVar, context, this.f);
            this.f2450q = true;
        }
        k2.r(this.f2451r);
        k2.f2621z.setInputMethodMode(2);
        Rect rect = this.f2565a;
        k2.f2619x = rect != null ? new Rect(rect) : null;
        k2.h();
        C0148s0 c0148s0 = k2.f2600c;
        c0148s0.setOnKeyListener(this);
        if (this.f2453t) {
            m mVar = this.f2438c;
            if (mVar.f2518m != null) {
                FrameLayout frameLayout = (FrameLayout) LayoutInflater.from(context).inflate(R.layout.abc_popup_menu_header_item_layout, (ViewGroup) c0148s0, false);
                TextView textView = (TextView) frameLayout.findViewById(android.R.id.title);
                if (textView != null) {
                    textView.setText(mVar.f2518m);
                }
                frameLayout.setEnabled(false);
                c0148s0.addHeaderView(frameLayout, null, false);
            }
        }
        k2.n(jVar);
        k2.h();
    }

    @Override // p011i.y
    public final void i(x xVar) {
        this.f2447n = xVar;
    }

    @Override // p011i.y
    public final boolean k(E e2) {
        if (e2.hasVisibleItems()) {
            View view = this.f2446m;
            w wVar = new w(this.g, this.b, view, e2, this.f2440e);
            x xVar = this.f2447n;
            wVar.f2571h = xVar;
            u uVar = wVar.f2572i;
            if (uVar != null) {
                uVar.i(xVar);
            }
            boolean zU = u.u(e2);
            wVar.g = zU;
            u uVar2 = wVar.f2572i;
            if (uVar2 != null) {
                uVar2.o(zU);
            }
            wVar.f2573j = this.f2444k;
            this.f2444k = null;
            this.f2438c.c(false);
            K0 k2 = this.f2441h;
            int width = k2.f;
            int i2 = k2.i();
            if ((Gravity.getAbsoluteGravity(this.f2452s, this.f2445l.getLayoutDirection()) & 7) == 5) {
                width += this.f2445l.getWidth();
            }
            if (!wVar.b()) {
                if (wVar.f2570e != null) {
                    wVar.d(width, i2, true, true);
                }
            }
            x xVar2 = this.f2447n;
            if (xVar2 != null) {
                xVar2.l(e2);
            }
            return true;
        }
        return false;
    }

    @Override // p011i.u
    public final void l(m mVar) {
    }

    @Override // p011i.u
    public final void n(View view) {
        this.f2445l = view;
    }

    @Override // p011i.u
    public final void o(boolean z2) {
        this.f2439d.f2505c = z2;
    }

    @Override // android.widget.PopupWindow.OnDismissListener
    public final void onDismiss() {
        this.f2449p = true;
        this.f2438c.c(true);
        ViewTreeObserver viewTreeObserver = this.f2448o;
        if (viewTreeObserver != null) {
            if (!viewTreeObserver.isAlive()) {
                this.f2448o = this.f2446m.getViewTreeObserver();
            }
            this.f2448o.removeGlobalOnLayoutListener(this.f2442i);
            this.f2448o = null;
        }
        this.f2446m.removeOnAttachStateChangeListener(this.f2443j);
        v vVar = this.f2444k;
        if (vVar != null) {
            vVar.onDismiss();
        }
    }

    @Override // android.view.View.OnKeyListener
    public final boolean onKey(View view, int i2, KeyEvent keyEvent) {
        if (keyEvent.getAction() != 1 || i2 != 82) {
            return false;
        }
        dismiss();
        return true;
    }

    @Override // p011i.u
    public final void p(int i2) {
        this.f2452s = i2;
    }

    @Override // p011i.u
    public final void q(int i2) {
        this.f2441h.f = i2;
    }

    @Override // p011i.u
    public final void r(PopupWindow.OnDismissListener onDismissListener) {
        this.f2444k = (v) onDismissListener;
    }

    @Override // p011i.u
    public final void s(boolean z2) {
        this.f2453t = z2;
    }

    @Override // p011i.u
    public final void t(int i2) {
        this.f2441h.l(i2);
    }
}
