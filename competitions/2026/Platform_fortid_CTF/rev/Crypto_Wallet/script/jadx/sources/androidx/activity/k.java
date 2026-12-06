package androidx.activity;

import I0.E;
import K.C0018j;
import K.InterfaceC0017i;
import android.annotation.SuppressLint;
import android.app.Activity;
import android.app.Application;
import android.content.Intent;
import android.content.res.Configuration;
import android.os.Build;
import android.os.Bundle;
import android.os.Trace;
import android.view.KeyEvent;
import android.view.Menu;
import android.view.MenuItem;
import android.view.View;
import android.view.Window;
import android.window.OnBackInvokedDispatcher;
import androidx.fragment.app.z;
import androidx.lifecycle.C;
import androidx.lifecycle.EnumC0088l;
import androidx.lifecycle.G;
import androidx.lifecycle.InterfaceC0084h;
import androidx.lifecycle.K;
import androidx.lifecycle.L;
import androidx.lifecycle.M;
import com.fortid.cryptowallet.R;
import java.util.ArrayList;
import java.util.Iterator;
import java.util.LinkedHashMap;
import java.util.concurrent.CopyOnWriteArrayList;
import java.util.concurrent.atomic.AtomicInteger;
import p006e.AbstractActivityC0104h;

/* JADX INFO: loaded from: classes.dex */
public abstract class k extends Activity implements M, InterfaceC0084h, a0.g, v, androidx.lifecycle.r, InterfaceC0017i {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final androidx.lifecycle.t f944a = new androidx.lifecycle.t(this);
    public final p000a.a b = new p000a.a();

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final C0018j f945c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public final androidx.lifecycle.t f946d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public final a0.f f947e;
    public L f;
    public u g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public final j f948h;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public final a0.f f949i;

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public final g f950j;

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public final CopyOnWriteArrayList f951k;

    /* JADX INFO: renamed from: l, reason: collision with root package name */
    public final CopyOnWriteArrayList f952l;

    /* JADX INFO: renamed from: m, reason: collision with root package name */
    public final CopyOnWriteArrayList f953m;

    /* JADX INFO: renamed from: n, reason: collision with root package name */
    public final CopyOnWriteArrayList f954n;

    /* JADX INFO: renamed from: o, reason: collision with root package name */
    public final CopyOnWriteArrayList f955o;

    /* JADX INFO: renamed from: p, reason: collision with root package name */
    public boolean f956p;

    /* JADX INFO: renamed from: q, reason: collision with root package name */
    public boolean f957q;

    /* JADX WARN: Type inference failed for: r5v0, types: [androidx.activity.d] */
    public k() {
        final AbstractActivityC0104h abstractActivityC0104h = (AbstractActivityC0104h) this;
        this.f945c = new C0018j(new G0.f(4, abstractActivityC0104h));
        androidx.lifecycle.t tVar = new androidx.lifecycle.t(this);
        this.f946d = tVar;
        a0.f fVar = new a0.f(this);
        this.f947e = fVar;
        this.g = null;
        j jVar = new j(abstractActivityC0104h);
        this.f948h = jVar;
        this.f949i = new a0.f(jVar, new S0.a() { // from class: androidx.activity.d
            @Override // S0.a
            public final Object a() {
                abstractActivityC0104h.reportFullyDrawn();
                return null;
            }
        });
        new AtomicInteger();
        this.f950j = new g();
        this.f951k = new CopyOnWriteArrayList();
        this.f952l = new CopyOnWriteArrayList();
        this.f953m = new CopyOnWriteArrayList();
        this.f954n = new CopyOnWriteArrayList();
        this.f955o = new CopyOnWriteArrayList();
        this.f956p = false;
        this.f957q = false;
        tVar.a(new androidx.lifecycle.p() { // from class: androidx.activity.ComponentActivity$2
            @Override // androidx.lifecycle.p
            public final void b(androidx.lifecycle.r rVar, EnumC0088l enumC0088l) {
                if (enumC0088l == EnumC0088l.ON_STOP) {
                    Window window = abstractActivityC0104h.getWindow();
                    View viewPeekDecorView = window != null ? window.peekDecorView() : null;
                    if (viewPeekDecorView != null) {
                        viewPeekDecorView.cancelPendingInputEvents();
                    }
                }
            }
        });
        tVar.a(new androidx.lifecycle.p() { // from class: androidx.activity.ComponentActivity$3
            @Override // androidx.lifecycle.p
            public final void b(androidx.lifecycle.r rVar, EnumC0088l enumC0088l) {
                if (enumC0088l == EnumC0088l.ON_DESTROY) {
                    abstractActivityC0104h.b.b = null;
                    if (!abstractActivityC0104h.isChangingConfigurations()) {
                        abstractActivityC0104h.c().a();
                    }
                    j jVar2 = abstractActivityC0104h.f948h;
                    AbstractActivityC0104h abstractActivityC0104h2 = jVar2.f943d;
                    abstractActivityC0104h2.getWindow().getDecorView().removeCallbacks(jVar2);
                    abstractActivityC0104h2.getWindow().getDecorView().getViewTreeObserver().removeOnDrawListener(jVar2);
                }
            }
        });
        tVar.a(new androidx.lifecycle.p() { // from class: androidx.activity.ComponentActivity$4
            @Override // androidx.lifecycle.p
            public final void b(androidx.lifecycle.r rVar, EnumC0088l enumC0088l) {
                AbstractActivityC0104h abstractActivityC0104h2 = abstractActivityC0104h;
                if (abstractActivityC0104h2.f == null) {
                    i iVar = (i) abstractActivityC0104h2.getLastNonConfigurationInstance();
                    if (iVar != null) {
                        abstractActivityC0104h2.f = iVar.f940a;
                    }
                    if (abstractActivityC0104h2.f == null) {
                        abstractActivityC0104h2.f = new L();
                    }
                }
                abstractActivityC0104h2.f946d.f(this);
            }
        });
        fVar.a();
        G.a(this);
        ((a0.e) fVar.f888c).e("android:support:activity-result", new e(0, abstractActivityC0104h));
        h(new f(abstractActivityC0104h, 0));
    }

    @Override // androidx.lifecycle.InterfaceC0084h
    public final V.c a() {
        V.c cVar = new V.c();
        Application application = getApplication();
        LinkedHashMap linkedHashMap = cVar.f609a;
        if (application != null) {
            linkedHashMap.put(K.f1459a, getApplication());
        }
        linkedHashMap.put(G.f1452a, this);
        linkedHashMap.put(G.b, this);
        if (getIntent() != null && getIntent().getExtras() != null) {
            linkedHashMap.put(G.f1453c, getIntent().getExtras());
        }
        return cVar;
    }

    @Override // a0.g
    public final a0.e b() {
        return (a0.e) this.f947e.f888c;
    }

    @Override // androidx.lifecycle.M
    public final L c() {
        if (getApplication() == null) {
            throw new IllegalStateException("Your activity is not yet attached to the Application instance. You can't request ViewModel before onCreate call.");
        }
        if (this.f == null) {
            i iVar = (i) getLastNonConfigurationInstance();
            if (iVar != null) {
                this.f = iVar.f940a;
            }
            if (this.f == null) {
                this.f = new L();
            }
        }
        return this.f;
    }

    @Override // androidx.lifecycle.r
    public final androidx.lifecycle.t d() {
        return this.f946d;
    }

    @Override // android.app.Activity, android.view.Window.Callback
    public boolean dispatchKeyEvent(KeyEvent keyEvent) {
        T0.c.e(keyEvent, "event");
        View decorView = getWindow().getDecorView();
        T0.c.d(decorView, "window.decorView");
        if (A.a.A(decorView, keyEvent)) {
            return true;
        }
        return A.a.B(this, decorView, this, keyEvent);
    }

    @Override // android.app.Activity, android.view.Window.Callback
    public final boolean dispatchKeyShortcutEvent(KeyEvent keyEvent) {
        T0.c.e(keyEvent, "event");
        View decorView = getWindow().getDecorView();
        T0.c.d(decorView, "window.decorView");
        if (A.a.A(decorView, keyEvent)) {
            return true;
        }
        return super.dispatchKeyShortcutEvent(keyEvent);
    }

    @Override // K.InterfaceC0017i
    public final boolean e(KeyEvent keyEvent) {
        T0.c.e(keyEvent, "event");
        return super.dispatchKeyEvent(keyEvent);
    }

    public final void g(J.a aVar) {
        this.f951k.add(aVar);
    }

    public final void h(p000a.b bVar) {
        p000a.a aVar = this.b;
        aVar.getClass();
        if (aVar.b != null) {
            bVar.a();
        }
        aVar.f880a.add(bVar);
    }

    public final u i() {
        if (this.g == null) {
            this.g = new u(new E(6, this));
            this.f946d.a(new androidx.lifecycle.p() { // from class: androidx.activity.ComponentActivity$6
                @Override // androidx.lifecycle.p
                public final void b(androidx.lifecycle.r rVar, EnumC0088l enumC0088l) {
                    if (enumC0088l != EnumC0088l.ON_CREATE || Build.VERSION.SDK_INT < 33) {
                        return;
                    }
                    u uVar = this.f925a.g;
                    OnBackInvokedDispatcher onBackInvokedDispatcherA = h.a((k) rVar);
                    uVar.getClass();
                    T0.c.e(onBackInvokedDispatcherA, "invoker");
                    uVar.f978e = onBackInvokedDispatcherA;
                    uVar.c(uVar.g);
                }
            });
        }
        return this.g;
    }

    public final void j(Bundle bundle) {
        super.onCreate(bundle);
        int i2 = androidx.lifecycle.E.b;
        C.b(this);
    }

    public final void k(Bundle bundle) {
        T0.c.e(bundle, "outState");
        this.f944a.g();
        super.onSaveInstanceState(bundle);
    }

    @Override // android.app.Activity
    public void onActivityResult(int i2, int i3, Intent intent) {
        if (this.f950j.a(i2, i3, intent)) {
            return;
        }
        super.onActivityResult(i2, i3, intent);
    }

    @Override // android.app.Activity
    public final void onBackPressed() {
        i().b();
    }

    @Override // android.app.Activity, android.content.ComponentCallbacks
    public void onConfigurationChanged(Configuration configuration) {
        super.onConfigurationChanged(configuration);
        Iterator it = this.f951k.iterator();
        while (it.hasNext()) {
            ((J.a) it.next()).a(configuration);
        }
    }

    @Override // android.app.Activity
    public void onCreate(Bundle bundle) {
        this.f947e.b(bundle);
        p000a.a aVar = this.b;
        aVar.getClass();
        aVar.b = this;
        Iterator it = aVar.f880a.iterator();
        while (it.hasNext()) {
            ((p000a.b) it.next()).a();
        }
        j(bundle);
        int i2 = androidx.lifecycle.E.b;
        C.b(this);
    }

    @Override // android.app.Activity, android.view.Window.Callback
    public final boolean onCreatePanelMenu(int i2, Menu menu) {
        if (i2 != 0) {
            return true;
        }
        super.onCreatePanelMenu(i2, menu);
        getMenuInflater();
        Iterator it = ((CopyOnWriteArrayList) this.f945c.f460c).iterator();
        while (it.hasNext()) {
            ((z) it.next()).f1442a.j();
        }
        return true;
    }

    @Override // android.app.Activity, android.view.Window.Callback
    public boolean onMenuItemSelected(int i2, MenuItem menuItem) {
        if (super.onMenuItemSelected(i2, menuItem)) {
            return true;
        }
        if (i2 != 0) {
            return false;
        }
        Iterator it = ((CopyOnWriteArrayList) this.f945c.f460c).iterator();
        while (it.hasNext()) {
            if (((z) it.next()).f1442a.o()) {
                return true;
            }
        }
        return false;
    }

    @Override // android.app.Activity
    public final void onMultiWindowModeChanged(boolean z2) {
        if (this.f956p) {
            return;
        }
        Iterator it = this.f954n.iterator();
        while (it.hasNext()) {
            ((J.a) it.next()).a(new p043z.e(z2));
        }
    }

    @Override // android.app.Activity
    public final void onNewIntent(Intent intent) {
        super.onNewIntent(intent);
        Iterator it = this.f953m.iterator();
        while (it.hasNext()) {
            ((J.a) it.next()).a(intent);
        }
    }

    @Override // android.app.Activity, android.view.Window.Callback
    public void onPanelClosed(int i2, Menu menu) {
        Iterator it = ((CopyOnWriteArrayList) this.f945c.f460c).iterator();
        while (it.hasNext()) {
            ((z) it.next()).f1442a.p();
        }
        super.onPanelClosed(i2, menu);
    }

    @Override // android.app.Activity
    public final void onPictureInPictureModeChanged(boolean z2) {
        if (this.f957q) {
            return;
        }
        Iterator it = this.f955o.iterator();
        while (it.hasNext()) {
            ((J.a) it.next()).a(new p043z.f(z2));
        }
    }

    @Override // android.app.Activity, android.view.Window.Callback
    public final boolean onPreparePanel(int i2, View view, Menu menu) {
        if (i2 != 0) {
            return true;
        }
        super.onPreparePanel(i2, view, menu);
        Iterator it = ((CopyOnWriteArrayList) this.f945c.f460c).iterator();
        while (it.hasNext()) {
            ((z) it.next()).f1442a.s();
        }
        return true;
    }

    @Override // android.app.Activity
    public void onRequestPermissionsResult(int i2, String[] strArr, int[] iArr) {
        if (this.f950j.a(i2, -1, new Intent().putExtra("androidx.activity.result.contract.extra.PERMISSIONS", strArr).putExtra("androidx.activity.result.contract.extra.PERMISSION_GRANT_RESULTS", iArr))) {
            return;
        }
        super.onRequestPermissionsResult(i2, strArr, iArr);
    }

    @Override // android.app.Activity
    public final Object onRetainNonConfigurationInstance() {
        i iVar;
        L l2 = this.f;
        if (l2 == null && (iVar = (i) getLastNonConfigurationInstance()) != null) {
            l2 = iVar.f940a;
        }
        if (l2 == null) {
            return null;
        }
        i iVar2 = new i();
        iVar2.f940a = l2;
        return iVar2;
    }

    @Override // android.app.Activity
    public final void onSaveInstanceState(Bundle bundle) {
        androidx.lifecycle.t tVar = this.f946d;
        if (tVar != null) {
            tVar.g();
        }
        k(bundle);
        this.f947e.c(bundle);
    }

    @Override // android.app.Activity, android.content.ComponentCallbacks2
    public final void onTrimMemory(int i2) {
        super.onTrimMemory(i2);
        Iterator it = this.f952l.iterator();
        while (it.hasNext()) {
            ((J.a) it.next()).a(Integer.valueOf(i2));
        }
    }

    @Override // android.app.Activity
    public final void reportFullyDrawn() {
        try {
            if (P.e.B()) {
                P.e.e("reportFullyDrawn() for ComponentActivity");
            }
            super.reportFullyDrawn();
            a0.f fVar = this.f949i;
            synchronized (fVar.b) {
                try {
                    fVar.f887a = true;
                    Iterator it = ((ArrayList) fVar.f888c).iterator();
                    while (it.hasNext()) {
                        ((S0.a) it.next()).a();
                    }
                    ((ArrayList) fVar.f888c).clear();
                } catch (Throwable th) {
                    throw th;
                }
            }
            Trace.endSection();
        } catch (Throwable th2) {
            Trace.endSection();
            throw th2;
        }
    }

    @Override // android.app.Activity
    public void setContentView(@SuppressLint({"UnknownNullness", "MissingNullability"}) View view) {
        G.b(getWindow().getDecorView(), this);
        View decorView = getWindow().getDecorView();
        T0.c.e(decorView, "<this>");
        decorView.setTag(R.id.view_tree_view_model_store_owner, this);
        P.e.Q(getWindow().getDecorView(), this);
        P.e.R(getWindow().getDecorView(), this);
        View decorView2 = getWindow().getDecorView();
        T0.c.e(decorView2, "<this>");
        decorView2.setTag(R.id.report_drawn, this);
        View decorView3 = getWindow().getDecorView();
        j jVar = this.f948h;
        if (!jVar.f942c) {
            jVar.f942c = true;
            decorView3.getViewTreeObserver().addOnDrawListener(jVar);
        }
        super.setContentView(view);
    }

    @Override // android.app.Activity
    public final void onMultiWindowModeChanged(boolean z2, Configuration configuration) {
        this.f956p = true;
        try {
            super.onMultiWindowModeChanged(z2, configuration);
            this.f956p = false;
            for (J.a aVar : this.f954n) {
                T0.c.e(configuration, "newConfig");
                aVar.a(new p043z.e(z2));
            }
        } catch (Throwable th) {
            this.f956p = false;
            throw th;
        }
    }

    @Override // android.app.Activity
    public final void onPictureInPictureModeChanged(boolean z2, Configuration configuration) {
        this.f957q = true;
        try {
            super.onPictureInPictureModeChanged(z2, configuration);
            this.f957q = false;
            for (J.a aVar : this.f955o) {
                T0.c.e(configuration, "newConfig");
                aVar.a(new p043z.f(z2));
            }
        } catch (Throwable th) {
            this.f957q = false;
            throw th;
        }
    }
}
