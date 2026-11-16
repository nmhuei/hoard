package androidx.fragment.app;

import android.app.Application;
import android.content.ComponentCallbacks;
import android.content.Context;
import android.content.ContextWrapper;
import android.content.Intent;
import android.content.res.Configuration;
import android.os.Bundle;
import android.os.Parcelable;
import android.util.Log;
import android.util.SparseArray;
import android.view.ContextMenu;
import android.view.LayoutInflater;
import android.view.View;
import android.view.ViewGroup;
import androidx.lifecycle.EnumC0089m;
import androidx.lifecycle.InterfaceC0084h;
import com.fortid.cryptowallet.R;
import java.util.ArrayList;
import java.util.HashMap;
import java.util.LinkedHashMap;
import java.util.UUID;
import java.util.concurrent.atomic.AtomicInteger;
import p006e.AbstractActivityC0104h;

/* JADX INFO: renamed from: androidx.fragment.app.q, reason: case insensitive filesystem */
/* JADX INFO: loaded from: classes.dex */
public abstract class AbstractComponentCallbacksC0075q implements ComponentCallbacks, View.OnCreateContextMenuListener, androidx.lifecycle.r, androidx.lifecycle.M, InterfaceC0084h, a0.g {

    /* JADX INFO: renamed from: S, reason: collision with root package name */
    public static final Object f1385S = new Object();

    /* JADX INFO: renamed from: A, reason: collision with root package name */
    public boolean f1386A;

    /* JADX INFO: renamed from: C, reason: collision with root package name */
    public boolean f1388C;

    /* JADX INFO: renamed from: D, reason: collision with root package name */
    public ViewGroup f1389D;

    /* JADX INFO: renamed from: E, reason: collision with root package name */
    public View f1390E;
    public boolean F;

    /* JADX INFO: renamed from: H, reason: collision with root package name */
    public C0074p f1392H;

    /* JADX INFO: renamed from: I, reason: collision with root package name */
    public boolean f1393I;

    /* JADX INFO: renamed from: J, reason: collision with root package name */
    public boolean f1394J;

    /* JADX INFO: renamed from: K, reason: collision with root package name */
    public String f1395K;

    /* JADX INFO: renamed from: M, reason: collision with root package name */
    public androidx.lifecycle.t f1397M;

    /* JADX INFO: renamed from: N, reason: collision with root package name */
    public N f1398N;

    /* JADX INFO: renamed from: P, reason: collision with root package name */
    public a0.f f1400P;

    /* JADX INFO: renamed from: Q, reason: collision with root package name */
    public final ArrayList f1401Q;

    /* JADX INFO: renamed from: R, reason: collision with root package name */
    public final C0072n f1402R;
    public Bundle b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public SparseArray f1404c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public Bundle f1405d;
    public Bundle f;
    public AbstractComponentCallbacksC0075q g;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public int f1408i;

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public boolean f1410k;

    /* JADX INFO: renamed from: l, reason: collision with root package name */
    public boolean f1411l;

    /* JADX INFO: renamed from: m, reason: collision with root package name */
    public boolean f1412m;

    /* JADX INFO: renamed from: n, reason: collision with root package name */
    public boolean f1413n;

    /* JADX INFO: renamed from: o, reason: collision with root package name */
    public boolean f1414o;

    /* JADX INFO: renamed from: p, reason: collision with root package name */
    public boolean f1415p;

    /* JADX INFO: renamed from: q, reason: collision with root package name */
    public int f1416q;

    /* JADX INFO: renamed from: r, reason: collision with root package name */
    public G f1417r;

    /* JADX INFO: renamed from: s, reason: collision with root package name */
    public C0076s f1418s;

    /* JADX INFO: renamed from: u, reason: collision with root package name */
    public AbstractComponentCallbacksC0075q f1420u;

    /* JADX INFO: renamed from: v, reason: collision with root package name */
    public int f1421v;

    /* JADX INFO: renamed from: w, reason: collision with root package name */
    public int f1422w;

    /* JADX INFO: renamed from: x, reason: collision with root package name */
    public String f1423x;

    /* JADX INFO: renamed from: y, reason: collision with root package name */
    public boolean f1424y;

    /* JADX INFO: renamed from: z, reason: collision with root package name */
    public boolean f1425z;

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public int f1403a = -1;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public String f1406e = UUID.randomUUID().toString();

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public String f1407h = null;

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public Boolean f1409j = null;

    /* JADX INFO: renamed from: t, reason: collision with root package name */
    public G f1419t = new G();

    /* JADX INFO: renamed from: B, reason: collision with root package name */
    public final boolean f1387B = true;

    /* JADX INFO: renamed from: G, reason: collision with root package name */
    public boolean f1391G = true;

    /* JADX INFO: renamed from: L, reason: collision with root package name */
    public EnumC0089m f1396L = EnumC0089m.f1473k;

    /* JADX INFO: renamed from: O, reason: collision with root package name */
    public final androidx.lifecycle.x f1399O = new androidx.lifecycle.x();

    public AbstractComponentCallbacksC0075q() {
        new AtomicInteger();
        this.f1401Q = new ArrayList();
        this.f1402R = new C0072n(this);
        k();
    }

    public void A(Bundle bundle) {
        this.f1388C = true;
    }

    public void B(LayoutInflater layoutInflater, ViewGroup viewGroup, Bundle bundle) {
        this.f1419t.J();
        this.f1415p = true;
        this.f1398N = new N(this, c());
        View viewT = t(layoutInflater, viewGroup);
        this.f1390E = viewT;
        if (viewT == null) {
            if (this.f1398N.f1306c != null) {
                throw new IllegalStateException("Called getViewLifecycleOwner() but onCreateView() returned null");
            }
            this.f1398N = null;
            return;
        }
        this.f1398N.f();
        androidx.lifecycle.G.b(this.f1390E, this.f1398N);
        View view = this.f1390E;
        N n2 = this.f1398N;
        T0.c.e(view, "<this>");
        view.setTag(R.id.view_tree_view_model_store_owner, n2);
        P.e.Q(this.f1390E, this.f1398N);
        androidx.lifecycle.x xVar = this.f1399O;
        N n3 = this.f1398N;
        xVar.getClass();
        androidx.lifecycle.x.a("setValue");
        xVar.g++;
        xVar.f1490e = n3;
        xVar.c(null);
    }

    public final Context C() {
        Context contextH = h();
        if (contextH != null) {
            return contextH;
        }
        throw new IllegalStateException("Fragment " + this + " not attached to a context.");
    }

    public final View D() {
        View view = this.f1390E;
        if (view != null) {
            return view;
        }
        throw new IllegalStateException("Fragment " + this + " did not return a View from onCreateView() or this was called before onCreateView().");
    }

    public final void E(Bundle bundle) {
        Parcelable parcelable;
        if (bundle == null || (parcelable = bundle.getParcelable("android:support:fragments")) == null) {
            return;
        }
        this.f1419t.P(parcelable);
        G g = this.f1419t;
        g.f1241E = false;
        g.F = false;
        g.f1247L.f1282h = false;
        g.t(1);
    }

    public final void F(int i2, int i3, int i4, int i5) {
        if (this.f1392H == null && i2 == 0 && i3 == 0 && i4 == 0 && i5 == 0) {
            return;
        }
        f().b = i2;
        f().f1378c = i3;
        f().f1379d = i4;
        f().f1380e = i5;
    }

    public final void G(Bundle bundle) {
        G g = this.f1417r;
        if (g != null && (g.f1241E || g.F)) {
            throw new IllegalStateException("Fragment already added and state has been saved");
        }
        this.f = bundle;
    }

    @Override // androidx.lifecycle.InterfaceC0084h
    public final V.c a() {
        Application application;
        Context applicationContext = C().getApplicationContext();
        while (true) {
            if (!(applicationContext instanceof ContextWrapper)) {
                application = null;
                break;
            }
            if (applicationContext instanceof Application) {
                application = (Application) applicationContext;
                break;
            }
            applicationContext = ((ContextWrapper) applicationContext).getBaseContext();
        }
        if (application == null && Log.isLoggable("FragmentManager", 3)) {
            Log.d("FragmentManager", "Could not find Application instance from Context " + C().getApplicationContext() + ", you will not be able to use AndroidViewModel with the default ViewModelProvider.Factory");
        }
        V.c cVar = new V.c();
        LinkedHashMap linkedHashMap = cVar.f609a;
        if (application != null) {
            linkedHashMap.put(androidx.lifecycle.K.f1459a, application);
        }
        linkedHashMap.put(androidx.lifecycle.G.f1452a, this);
        linkedHashMap.put(androidx.lifecycle.G.b, this);
        Bundle bundle = this.f;
        if (bundle != null) {
            linkedHashMap.put(androidx.lifecycle.G.f1453c, bundle);
        }
        return cVar;
    }

    @Override // a0.g
    public final a0.e b() {
        return (a0.e) this.f1400P.f888c;
    }

    @Override // androidx.lifecycle.M
    public final androidx.lifecycle.L c() {
        if (this.f1417r == null) {
            throw new IllegalStateException("Can't access ViewModels from detached fragment");
        }
        if (i() == 1) {
            throw new IllegalStateException("Calling getViewModelStore() before a Fragment reaches onCreate() when using setMaxLifecycle(INITIALIZED) is not supported");
        }
        HashMap map = this.f1417r.f1247L.f1281e;
        androidx.lifecycle.L l2 = (androidx.lifecycle.L) map.get(this.f1406e);
        if (l2 != null) {
            return l2;
        }
        androidx.lifecycle.L l3 = new androidx.lifecycle.L();
        map.put(this.f1406e, l3);
        return l3;
    }

    @Override // androidx.lifecycle.r
    public final androidx.lifecycle.t d() {
        return this.f1397M;
    }

    public P.e e() {
        return new C0073o(this);
    }

    public final C0074p f() {
        if (this.f1392H == null) {
            C0074p c0074p = new C0074p();
            Object obj = f1385S;
            c0074p.g = obj;
            c0074p.f1381h = obj;
            c0074p.f1382i = obj;
            c0074p.f1383j = 1.0f;
            c0074p.f1384k = null;
            this.f1392H = c0074p;
        }
        return this.f1392H;
    }

    public final G g() {
        if (this.f1418s != null) {
            return this.f1419t;
        }
        throw new IllegalStateException("Fragment " + this + " has not been attached yet.");
    }

    public final Context h() {
        C0076s c0076s = this.f1418s;
        if (c0076s == null) {
            return null;
        }
        return c0076s.f1427h;
    }

    public final int i() {
        EnumC0089m enumC0089m = this.f1396L;
        return (enumC0089m == EnumC0089m.f1470h || this.f1420u == null) ? enumC0089m.ordinal() : Math.min(enumC0089m.ordinal(), this.f1420u.i());
    }

    public final G j() {
        G g = this.f1417r;
        if (g != null) {
            return g;
        }
        throw new IllegalStateException("Fragment " + this + " not associated with a fragment manager.");
    }

    public final void k() {
        this.f1397M = new androidx.lifecycle.t(this);
        this.f1400P = new a0.f(this);
        ArrayList arrayList = this.f1401Q;
        C0072n c0072n = this.f1402R;
        if (arrayList.contains(c0072n)) {
            return;
        }
        if (this.f1403a >= 0) {
            c0072n.a();
        } else {
            arrayList.add(c0072n);
        }
    }

    public final void l() {
        k();
        this.f1395K = this.f1406e;
        this.f1406e = UUID.randomUUID().toString();
        this.f1410k = false;
        this.f1411l = false;
        this.f1412m = false;
        this.f1413n = false;
        this.f1414o = false;
        this.f1416q = 0;
        this.f1417r = null;
        this.f1419t = new G();
        this.f1418s = null;
        this.f1421v = 0;
        this.f1422w = 0;
        this.f1423x = null;
        this.f1424y = false;
        this.f1425z = false;
    }

    public final boolean m() {
        return this.f1418s != null && this.f1410k;
    }

    public final boolean n() {
        if (!this.f1424y) {
            G g = this.f1417r;
            if (g == null) {
                return false;
            }
            AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q = this.f1420u;
            g.getClass();
            if (!(abstractComponentCallbacksC0075q == null ? false : abstractComponentCallbacksC0075q.n())) {
                return false;
            }
        }
        return true;
    }

    public final boolean o() {
        return this.f1416q > 0;
    }

    @Override // android.content.ComponentCallbacks
    public final void onConfigurationChanged(Configuration configuration) {
        this.f1388C = true;
    }

    @Override // android.view.View.OnCreateContextMenuListener
    public final void onCreateContextMenu(ContextMenu contextMenu, View view, ContextMenu.ContextMenuInfo contextMenuInfo) {
        C0076s c0076s = this.f1418s;
        AbstractActivityC0104h abstractActivityC0104h = c0076s == null ? null : c0076s.g;
        if (abstractActivityC0104h != null) {
            abstractActivityC0104h.onCreateContextMenu(contextMenu, view, contextMenuInfo);
            return;
        }
        throw new IllegalStateException("Fragment " + this + " not attached to an activity.");
    }

    @Override // android.content.ComponentCallbacks
    public final void onLowMemory() {
        this.f1388C = true;
    }

    public void p() {
        this.f1388C = true;
    }

    public final void q(int i2, int i3, Intent intent) {
        if (Log.isLoggable("FragmentManager", 2)) {
            Log.v("FragmentManager", "Fragment " + this + " received the following in onActivityResult(): requestCode: " + i2 + " resultCode: " + i3 + " data: " + intent);
        }
    }

    public void r(AbstractActivityC0104h abstractActivityC0104h) {
        this.f1388C = true;
        C0076s c0076s = this.f1418s;
        if ((c0076s == null ? null : c0076s.g) != null) {
            this.f1388C = true;
        }
    }

    public void s(Bundle bundle) {
        this.f1388C = true;
        E(bundle);
        G g = this.f1419t;
        if (g.f1264s >= 1) {
            return;
        }
        g.f1241E = false;
        g.F = false;
        g.f1247L.f1282h = false;
        g.t(1);
    }

    public View t(LayoutInflater layoutInflater, ViewGroup viewGroup) {
        return null;
    }

    public final String toString() {
        StringBuilder sb = new StringBuilder(128);
        sb.append(getClass().getSimpleName());
        sb.append("{");
        sb.append(Integer.toHexString(System.identityHashCode(this)));
        sb.append("} (");
        sb.append(this.f1406e);
        if (this.f1421v != 0) {
            sb.append(" id=0x");
            sb.append(Integer.toHexString(this.f1421v));
        }
        if (this.f1423x != null) {
            sb.append(" tag=");
            sb.append(this.f1423x);
        }
        sb.append(")");
        return sb.toString();
    }

    public void u() {
        this.f1388C = true;
    }

    public void v() {
        this.f1388C = true;
    }

    public LayoutInflater w(Bundle bundle) {
        C0076s c0076s = this.f1418s;
        if (c0076s == null) {
            throw new IllegalStateException("onGetLayoutInflater() cannot be executed until the Fragment is attached to the FragmentManager.");
        }
        AbstractActivityC0104h abstractActivityC0104h = c0076s.f1430k;
        LayoutInflater layoutInflaterCloneInContext = abstractActivityC0104h.getLayoutInflater().cloneInContext(abstractActivityC0104h);
        layoutInflaterCloneInContext.setFactory2(this.f1419t.f);
        return layoutInflaterCloneInContext;
    }

    public abstract void x(Bundle bundle);

    public void y() {
        this.f1388C = true;
    }

    public void z() {
        this.f1388C = true;
    }
}
