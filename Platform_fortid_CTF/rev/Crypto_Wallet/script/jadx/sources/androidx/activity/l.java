package androidx.activity;

import android.app.Dialog;
import android.content.Context;
import android.os.Build;
import android.os.Bundle;
import android.view.View;
import android.view.ViewGroup;
import android.view.Window;
import android.window.OnBackInvokedDispatcher;
import androidx.lifecycle.EnumC0088l;
import androidx.lifecycle.G;

/* JADX INFO: loaded from: classes.dex */
public class l extends Dialog implements androidx.lifecycle.r, v, a0.g {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public androidx.lifecycle.t f958a;
    public final a0.f b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final u f959c;

    public l(Context context, int i2) {
        super(context, i2);
        this.b = new a0.f(this);
        this.f959c = new u(new G0.f(6, this));
    }

    public static void a(l lVar) {
        T0.c.e(lVar, "this$0");
        super.onBackPressed();
    }

    @Override // android.app.Dialog
    public void addContentView(View view, ViewGroup.LayoutParams layoutParams) {
        T0.c.e(view, "view");
        e();
        super.addContentView(view, layoutParams);
    }

    @Override // a0.g
    public final a0.e b() {
        return (a0.e) this.b.f888c;
    }

    public final androidx.lifecycle.t c() {
        androidx.lifecycle.t tVar = this.f958a;
        if (tVar != null) {
            return tVar;
        }
        androidx.lifecycle.t tVar2 = new androidx.lifecycle.t(this);
        this.f958a = tVar2;
        return tVar2;
    }

    @Override // androidx.lifecycle.r
    public final androidx.lifecycle.t d() {
        return c();
    }

    public final void e() {
        Window window = getWindow();
        T0.c.b(window);
        View decorView = window.getDecorView();
        T0.c.d(decorView, "window!!.decorView");
        G.b(decorView, this);
        Window window2 = getWindow();
        T0.c.b(window2);
        View decorView2 = window2.getDecorView();
        T0.c.d(decorView2, "window!!.decorView");
        P.e.R(decorView2, this);
        Window window3 = getWindow();
        T0.c.b(window3);
        View decorView3 = window3.getDecorView();
        T0.c.d(decorView3, "window!!.decorView");
        P.e.Q(decorView3, this);
    }

    @Override // android.app.Dialog
    public final void onBackPressed() {
        this.f959c.b();
    }

    @Override // android.app.Dialog
    public void onCreate(Bundle bundle) {
        super.onCreate(bundle);
        if (Build.VERSION.SDK_INT >= 33) {
            OnBackInvokedDispatcher onBackInvokedDispatcher = getOnBackInvokedDispatcher();
            T0.c.d(onBackInvokedDispatcher, "onBackInvokedDispatcher");
            u uVar = this.f959c;
            uVar.getClass();
            uVar.f978e = onBackInvokedDispatcher;
            uVar.c(uVar.g);
        }
        this.b.b(bundle);
        c().d(EnumC0088l.ON_CREATE);
    }

    @Override // android.app.Dialog
    public final Bundle onSaveInstanceState() {
        Bundle bundleOnSaveInstanceState = super.onSaveInstanceState();
        T0.c.d(bundleOnSaveInstanceState, "super.onSaveInstanceState()");
        this.b.c(bundleOnSaveInstanceState);
        return bundleOnSaveInstanceState;
    }

    @Override // android.app.Dialog
    public final void onStart() {
        super.onStart();
        c().d(EnumC0088l.ON_RESUME);
    }

    @Override // android.app.Dialog
    public void onStop() {
        c().d(EnumC0088l.ON_DESTROY);
        this.f958a = null;
        super.onStop();
    }

    @Override // android.app.Dialog
    public void setContentView(int i2) {
        e();
        super.setContentView(i2);
    }

    @Override // android.app.Dialog
    public void setContentView(View view) {
        T0.c.e(view, "view");
        e();
        super.setContentView(view);
    }

    @Override // android.app.Dialog
    public void setContentView(View view, ViewGroup.LayoutParams layoutParams) {
        T0.c.e(view, "view");
        e();
        super.setContentView(view, layoutParams);
    }
}
