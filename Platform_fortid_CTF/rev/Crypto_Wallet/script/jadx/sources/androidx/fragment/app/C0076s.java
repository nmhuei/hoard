package androidx.fragment.app;

import android.os.Handler;
import android.view.View;
import android.view.Window;
import p006e.AbstractActivityC0104h;

/* JADX INFO: renamed from: androidx.fragment.app.s, reason: case insensitive filesystem */
/* JADX INFO: loaded from: classes.dex */
public final class C0076s extends P.e implements androidx.lifecycle.M, androidx.activity.v, a0.g, J {
    public final AbstractActivityC0104h g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public final AbstractActivityC0104h f1427h;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public final Handler f1428i;

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public final G f1429j;

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public final /* synthetic */ AbstractActivityC0104h f1430k;

    public C0076s(AbstractActivityC0104h abstractActivityC0104h) {
        this.f1430k = abstractActivityC0104h;
        Handler handler = new Handler();
        this.f1429j = new G();
        this.g = abstractActivityC0104h;
        this.f1427h = abstractActivityC0104h;
        this.f1428i = handler;
    }

    @Override // P.e
    public final View G(int i2) {
        return this.f1430k.findViewById(i2);
    }

    @Override // P.e
    public final boolean H() {
        Window window = this.f1430k.getWindow();
        return (window == null || window.peekDecorView() == null) ? false : true;
    }

    @Override // androidx.fragment.app.J
    public final void a() {
    }

    @Override // a0.g
    public final a0.e b() {
        return (a0.e) this.f1430k.f947e.f888c;
    }

    @Override // androidx.lifecycle.M
    public final androidx.lifecycle.L c() {
        return this.f1430k.c();
    }

    @Override // androidx.lifecycle.r
    public final androidx.lifecycle.t d() {
        return this.f1430k.f2153s;
    }
}
