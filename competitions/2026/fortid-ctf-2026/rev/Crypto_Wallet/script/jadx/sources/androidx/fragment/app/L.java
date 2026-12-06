package androidx.fragment.app;

import K.AbstractC0033z;
import android.content.res.Resources;
import android.os.Bundle;
import android.os.Parcelable;
import android.util.Log;
import android.util.SparseArray;
import android.view.LayoutInflater;
import android.view.View;
import android.view.ViewGroup;
import android.view.ViewParent;
import androidx.lifecycle.EnumC0088l;
import androidx.lifecycle.EnumC0089m;
import com.fortid.cryptowallet.R;
import java.util.ArrayList;
import java.util.HashMap;
import java.util.Iterator;
import java.util.WeakHashMap;
import p006e.AbstractActivityC0104h;

/* JADX INFO: loaded from: classes.dex */
public final class L {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final B.i f1295a;
    public final H0.n b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final AbstractComponentCallbacksC0075q f1296c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public boolean f1297d = false;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public int f1298e = -1;

    public L(B.i iVar, H0.n nVar, AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q) {
        this.f1295a = iVar;
        this.b = nVar;
        this.f1296c = abstractComponentCallbacksC0075q;
    }

    public final void a() {
        boolean zIsLoggable = Log.isLoggable("FragmentManager", 3);
        AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q = this.f1296c;
        if (zIsLoggable) {
            Log.d("FragmentManager", "moveto ACTIVITY_CREATED: " + abstractComponentCallbacksC0075q);
        }
        Bundle bundle = abstractComponentCallbacksC0075q.b;
        abstractComponentCallbacksC0075q.f1419t.J();
        abstractComponentCallbacksC0075q.f1403a = 3;
        abstractComponentCallbacksC0075q.f1388C = false;
        abstractComponentCallbacksC0075q.p();
        if (!abstractComponentCallbacksC0075q.f1388C) {
            throw new S("Fragment " + abstractComponentCallbacksC0075q + " did not call through to super.onActivityCreated()");
        }
        if (Log.isLoggable("FragmentManager", 3)) {
            Log.d("FragmentManager", "moveto RESTORE_VIEW_STATE: " + abstractComponentCallbacksC0075q);
        }
        View view = abstractComponentCallbacksC0075q.f1390E;
        if (view != null) {
            Bundle bundle2 = abstractComponentCallbacksC0075q.b;
            SparseArray<Parcelable> sparseArray = abstractComponentCallbacksC0075q.f1404c;
            if (sparseArray != null) {
                view.restoreHierarchyState(sparseArray);
                abstractComponentCallbacksC0075q.f1404c = null;
            }
            if (abstractComponentCallbacksC0075q.f1390E != null) {
                abstractComponentCallbacksC0075q.f1398N.f1307d.b(abstractComponentCallbacksC0075q.f1405d);
                abstractComponentCallbacksC0075q.f1405d = null;
            }
            abstractComponentCallbacksC0075q.f1388C = false;
            abstractComponentCallbacksC0075q.A(bundle2);
            if (!abstractComponentCallbacksC0075q.f1388C) {
                throw new S("Fragment " + abstractComponentCallbacksC0075q + " did not call through to super.onViewStateRestored()");
            }
            if (abstractComponentCallbacksC0075q.f1390E != null) {
                abstractComponentCallbacksC0075q.f1398N.e(EnumC0088l.ON_CREATE);
            }
        }
        abstractComponentCallbacksC0075q.b = null;
        G g = abstractComponentCallbacksC0075q.f1419t;
        g.f1241E = false;
        g.F = false;
        g.f1247L.f1282h = false;
        g.t(4);
        this.f1295a.f(false);
    }

    public final void b() {
        View view;
        View view2;
        H0.n nVar = this.b;
        nVar.getClass();
        AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q = this.f1296c;
        ViewGroup viewGroup = abstractComponentCallbacksC0075q.f1389D;
        int iIndexOfChild = -1;
        if (viewGroup != null) {
            ArrayList arrayList = (ArrayList) nVar.f260a;
            int iIndexOf = arrayList.indexOf(abstractComponentCallbacksC0075q);
            for (int i2 = iIndexOf - 1; i2 >= 0; i2--) {
                AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q2 = (AbstractComponentCallbacksC0075q) arrayList.get(i2);
                if (abstractComponentCallbacksC0075q2.f1389D == viewGroup && (view2 = abstractComponentCallbacksC0075q2.f1390E) != null) {
                    iIndexOfChild = viewGroup.indexOfChild(view2) + 1;
                }
            }
            while (true) {
                iIndexOf++;
                if (iIndexOf >= arrayList.size()) {
                    break;
                }
                AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q3 = (AbstractComponentCallbacksC0075q) arrayList.get(iIndexOf);
                if (abstractComponentCallbacksC0075q3.f1389D == viewGroup && (view = abstractComponentCallbacksC0075q3.f1390E) != null) {
                    iIndexOfChild = viewGroup.indexOfChild(view);
                    break;
                }
            }
        }
        abstractComponentCallbacksC0075q.f1389D.addView(abstractComponentCallbacksC0075q.f1390E, iIndexOfChild);
    }

    public final void c() {
        boolean zIsLoggable = Log.isLoggable("FragmentManager", 3);
        AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q = this.f1296c;
        if (zIsLoggable) {
            Log.d("FragmentManager", "moveto ATTACHED: " + abstractComponentCallbacksC0075q);
        }
        AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q2 = abstractComponentCallbacksC0075q.g;
        L l2 = null;
        H0.n nVar = this.b;
        if (abstractComponentCallbacksC0075q2 != null) {
            L l3 = (L) ((HashMap) nVar.b).get(abstractComponentCallbacksC0075q2.f1406e);
            if (l3 == null) {
                throw new IllegalStateException("Fragment " + abstractComponentCallbacksC0075q + " declared target fragment " + abstractComponentCallbacksC0075q.g + " that does not belong to this FragmentManager!");
            }
            abstractComponentCallbacksC0075q.f1407h = abstractComponentCallbacksC0075q.g.f1406e;
            abstractComponentCallbacksC0075q.g = null;
            l2 = l3;
        } else {
            String str = abstractComponentCallbacksC0075q.f1407h;
            if (str != null && (l2 = (L) ((HashMap) nVar.b).get(str)) == null) {
                throw new IllegalStateException("Fragment " + abstractComponentCallbacksC0075q + " declared target fragment " + abstractComponentCallbacksC0075q.f1407h + " that does not belong to this FragmentManager!");
            }
        }
        if (l2 != null) {
            l2.k();
        }
        G g = abstractComponentCallbacksC0075q.f1417r;
        abstractComponentCallbacksC0075q.f1418s = g.f1265t;
        abstractComponentCallbacksC0075q.f1420u = g.f1267v;
        B.i iVar = this.f1295a;
        iVar.m(false);
        ArrayList arrayList = abstractComponentCallbacksC0075q.f1401Q;
        Iterator it = arrayList.iterator();
        while (it.hasNext()) {
            ((C0072n) it.next()).a();
        }
        arrayList.clear();
        abstractComponentCallbacksC0075q.f1419t.b(abstractComponentCallbacksC0075q.f1418s, abstractComponentCallbacksC0075q.e(), abstractComponentCallbacksC0075q);
        abstractComponentCallbacksC0075q.f1403a = 0;
        abstractComponentCallbacksC0075q.f1388C = false;
        abstractComponentCallbacksC0075q.r(abstractComponentCallbacksC0075q.f1418s.f1427h);
        if (!abstractComponentCallbacksC0075q.f1388C) {
            throw new S("Fragment " + abstractComponentCallbacksC0075q + " did not call through to super.onAttach()");
        }
        Iterator it2 = abstractComponentCallbacksC0075q.f1417r.f1258m.iterator();
        while (it2.hasNext()) {
            ((J) it2.next()).a();
        }
        G g2 = abstractComponentCallbacksC0075q.f1419t;
        g2.f1241E = false;
        g2.F = false;
        g2.f1247L.f1282h = false;
        g2.t(0);
        iVar.g(false);
    }

    public final int d() {
        Q q2;
        AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q = this.f1296c;
        if (abstractComponentCallbacksC0075q.f1417r == null) {
            return abstractComponentCallbacksC0075q.f1403a;
        }
        int iMin = this.f1298e;
        int iOrdinal = abstractComponentCallbacksC0075q.f1396L.ordinal();
        int i2 = 0;
        if (iOrdinal == 1) {
            iMin = Math.min(iMin, 0);
        } else if (iOrdinal == 2) {
            iMin = Math.min(iMin, 1);
        } else if (iOrdinal == 3) {
            iMin = Math.min(iMin, 5);
        } else if (iOrdinal != 4) {
            iMin = Math.min(iMin, -1);
        }
        if (abstractComponentCallbacksC0075q.f1412m) {
            if (abstractComponentCallbacksC0075q.f1413n) {
                iMin = Math.max(this.f1298e, 2);
                View view = abstractComponentCallbacksC0075q.f1390E;
                if (view != null && view.getParent() == null) {
                    iMin = Math.min(iMin, 2);
                }
            } else {
                iMin = this.f1298e < 4 ? Math.min(iMin, abstractComponentCallbacksC0075q.f1403a) : Math.min(iMin, 1);
            }
        }
        if (!abstractComponentCallbacksC0075q.f1410k) {
            iMin = Math.min(iMin, 1);
        }
        ViewGroup viewGroup = abstractComponentCallbacksC0075q.f1389D;
        if (viewGroup != null) {
            C0067i c0067iF = C0067i.f(viewGroup, abstractComponentCallbacksC0075q.j().C());
            c0067iF.getClass();
            Q qD = c0067iF.d(abstractComponentCallbacksC0075q);
            i2 = qD != null ? qD.b : 0;
            Iterator it = c0067iF.f1357c.iterator();
            while (true) {
                if (!it.hasNext()) {
                    q2 = null;
                    break;
                }
                q2 = (Q) it.next();
                if (q2.f1312c.equals(abstractComponentCallbacksC0075q) && !q2.f) {
                    break;
                }
            }
            if (q2 != null && (i2 == 0 || i2 == 1)) {
                i2 = q2.b;
            }
        }
        if (i2 == 2) {
            iMin = Math.min(iMin, 6);
        } else if (i2 == 3) {
            iMin = Math.max(iMin, 3);
        } else if (abstractComponentCallbacksC0075q.f1411l) {
            iMin = abstractComponentCallbacksC0075q.o() ? Math.min(iMin, 1) : Math.min(iMin, -1);
        }
        if (abstractComponentCallbacksC0075q.F && abstractComponentCallbacksC0075q.f1403a < 5) {
            iMin = Math.min(iMin, 4);
        }
        if (Log.isLoggable("FragmentManager", 2)) {
            Log.v("FragmentManager", "computeExpectedState() of " + iMin + " for " + abstractComponentCallbacksC0075q);
        }
        return iMin;
    }

    public final void e() {
        boolean zIsLoggable = Log.isLoggable("FragmentManager", 3);
        final AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q = this.f1296c;
        if (zIsLoggable) {
            Log.d("FragmentManager", "moveto CREATED: " + abstractComponentCallbacksC0075q);
        }
        if (abstractComponentCallbacksC0075q.f1394J) {
            abstractComponentCallbacksC0075q.E(abstractComponentCallbacksC0075q.b);
            abstractComponentCallbacksC0075q.f1403a = 1;
            return;
        }
        B.i iVar = this.f1295a;
        iVar.n(false);
        Bundle bundle = abstractComponentCallbacksC0075q.b;
        abstractComponentCallbacksC0075q.f1419t.J();
        abstractComponentCallbacksC0075q.f1403a = 1;
        abstractComponentCallbacksC0075q.f1388C = false;
        abstractComponentCallbacksC0075q.f1397M.a(new androidx.lifecycle.p() { // from class: androidx.fragment.app.Fragment$6
            @Override // androidx.lifecycle.p
            public final void b(androidx.lifecycle.r rVar, EnumC0088l enumC0088l) {
                View view;
                if (enumC0088l != EnumC0088l.ON_STOP || (view = abstractComponentCallbacksC0075q.f1390E) == null) {
                    return;
                }
                view.cancelPendingInputEvents();
            }
        });
        abstractComponentCallbacksC0075q.f1400P.b(bundle);
        abstractComponentCallbacksC0075q.s(bundle);
        abstractComponentCallbacksC0075q.f1394J = true;
        if (abstractComponentCallbacksC0075q.f1388C) {
            abstractComponentCallbacksC0075q.f1397M.d(EnumC0088l.ON_CREATE);
            iVar.i(false);
        } else {
            throw new S("Fragment " + abstractComponentCallbacksC0075q + " did not call through to super.onCreate()");
        }
    }

    public final void f() {
        String resourceName;
        AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q = this.f1296c;
        if (abstractComponentCallbacksC0075q.f1412m) {
            return;
        }
        if (Log.isLoggable("FragmentManager", 3)) {
            Log.d("FragmentManager", "moveto CREATE_VIEW: " + abstractComponentCallbacksC0075q);
        }
        LayoutInflater layoutInflaterW = abstractComponentCallbacksC0075q.w(abstractComponentCallbacksC0075q.b);
        ViewGroup viewGroup = abstractComponentCallbacksC0075q.f1389D;
        if (viewGroup == null) {
            int i2 = abstractComponentCallbacksC0075q.f1422w;
            if (i2 == 0) {
                viewGroup = null;
            } else {
                if (i2 == -1) {
                    throw new IllegalArgumentException("Cannot create fragment " + abstractComponentCallbacksC0075q + " for a container view with no id");
                }
                viewGroup = (ViewGroup) abstractComponentCallbacksC0075q.f1417r.f1266u.G(i2);
                if (viewGroup == null) {
                    if (!abstractComponentCallbacksC0075q.f1414o) {
                        try {
                            resourceName = abstractComponentCallbacksC0075q.C().getResources().getResourceName(abstractComponentCallbacksC0075q.f1422w);
                        } catch (Resources.NotFoundException unused) {
                            resourceName = "unknown";
                        }
                        throw new IllegalArgumentException("No view found for id 0x" + Integer.toHexString(abstractComponentCallbacksC0075q.f1422w) + " (" + resourceName + ") for fragment " + abstractComponentCallbacksC0075q);
                    }
                } else if (!(viewGroup instanceof FragmentContainerView)) {
                    T.c cVar = T.d.f599a;
                    T.d.b(new T.a(abstractComponentCallbacksC0075q, "Attempting to add fragment " + abstractComponentCallbacksC0075q + " to container " + viewGroup + " which is not a FragmentContainerView"));
                    T.d.a(abstractComponentCallbacksC0075q).getClass();
                }
            }
        }
        abstractComponentCallbacksC0075q.f1389D = viewGroup;
        abstractComponentCallbacksC0075q.B(layoutInflaterW, viewGroup, abstractComponentCallbacksC0075q.b);
        View view = abstractComponentCallbacksC0075q.f1390E;
        if (view != null) {
            view.setSaveFromParentEnabled(false);
            abstractComponentCallbacksC0075q.f1390E.setTag(R.id.fragment_container_view_tag, abstractComponentCallbacksC0075q);
            if (viewGroup != null) {
                b();
            }
            if (abstractComponentCallbacksC0075q.f1424y) {
                abstractComponentCallbacksC0075q.f1390E.setVisibility(8);
            }
            View view2 = abstractComponentCallbacksC0075q.f1390E;
            WeakHashMap weakHashMap = K.J.f401a;
            if (view2.isAttachedToWindow()) {
                AbstractC0033z.c(abstractComponentCallbacksC0075q.f1390E);
            } else {
                View view3 = abstractComponentCallbacksC0075q.f1390E;
                view3.addOnAttachStateChangeListener(new I0.q(1, view3));
            }
            abstractComponentCallbacksC0075q.f1419t.t(2);
            this.f1295a.t(false);
            int visibility = abstractComponentCallbacksC0075q.f1390E.getVisibility();
            abstractComponentCallbacksC0075q.f().f1383j = abstractComponentCallbacksC0075q.f1390E.getAlpha();
            if (abstractComponentCallbacksC0075q.f1389D != null && visibility == 0) {
                View viewFindFocus = abstractComponentCallbacksC0075q.f1390E.findFocus();
                if (viewFindFocus != null) {
                    abstractComponentCallbacksC0075q.f().f1384k = viewFindFocus;
                    if (Log.isLoggable("FragmentManager", 2)) {
                        Log.v("FragmentManager", "requestFocus: Saved focused view " + viewFindFocus + " for Fragment " + abstractComponentCallbacksC0075q);
                    }
                }
                abstractComponentCallbacksC0075q.f1390E.setAlpha(0.0f);
            }
        }
        abstractComponentCallbacksC0075q.f1403a = 2;
    }

    public final void g() {
        boolean z2;
        AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075qD;
        boolean zIsLoggable = Log.isLoggable("FragmentManager", 3);
        AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q = this.f1296c;
        if (zIsLoggable) {
            Log.d("FragmentManager", "movefrom CREATED: " + abstractComponentCallbacksC0075q);
        }
        boolean z3 = abstractComponentCallbacksC0075q.f1411l && !abstractComponentCallbacksC0075q.o();
        H0.n nVar = this.b;
        if (z3) {
        }
        if (!z3) {
            I i2 = (I) nVar.f262d;
            if (!((i2.f1279c.containsKey(abstractComponentCallbacksC0075q.f1406e) && i2.f) ? i2.g : true)) {
                String str = abstractComponentCallbacksC0075q.f1407h;
                if (str != null && (abstractComponentCallbacksC0075qD = nVar.d(str)) != null && abstractComponentCallbacksC0075qD.f1386A) {
                    abstractComponentCallbacksC0075q.g = abstractComponentCallbacksC0075qD;
                }
                abstractComponentCallbacksC0075q.f1403a = 0;
                return;
            }
        }
        C0076s c0076s = abstractComponentCallbacksC0075q.f1418s;
        if (c0076s != null) {
            z2 = ((I) nVar.f262d).g;
        } else {
            AbstractActivityC0104h abstractActivityC0104h = c0076s.f1427h;
            z2 = abstractActivityC0104h != null ? !abstractActivityC0104h.isChangingConfigurations() : true;
        }
        if (z3 || z2) {
            ((I) nVar.f262d).b(abstractComponentCallbacksC0075q);
        }
        abstractComponentCallbacksC0075q.f1419t.k();
        abstractComponentCallbacksC0075q.f1397M.d(EnumC0088l.ON_DESTROY);
        abstractComponentCallbacksC0075q.f1403a = 0;
        abstractComponentCallbacksC0075q.f1394J = false;
        abstractComponentCallbacksC0075q.f1388C = true;
        this.f1295a.j(false);
        for (L l2 : nVar.g()) {
            if (l2 != null) {
                String str2 = abstractComponentCallbacksC0075q.f1406e;
                AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q2 = l2.f1296c;
                if (str2.equals(abstractComponentCallbacksC0075q2.f1407h)) {
                    abstractComponentCallbacksC0075q2.g = abstractComponentCallbacksC0075q;
                    abstractComponentCallbacksC0075q2.f1407h = null;
                }
            }
        }
        String str3 = abstractComponentCallbacksC0075q.f1407h;
        if (str3 != null) {
            abstractComponentCallbacksC0075q.g = nVar.d(str3);
        }
        nVar.m(this);
    }

    public final void h() {
        View view;
        boolean zIsLoggable = Log.isLoggable("FragmentManager", 3);
        AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q = this.f1296c;
        if (zIsLoggable) {
            Log.d("FragmentManager", "movefrom CREATE_VIEW: " + abstractComponentCallbacksC0075q);
        }
        ViewGroup viewGroup = abstractComponentCallbacksC0075q.f1389D;
        if (viewGroup != null && (view = abstractComponentCallbacksC0075q.f1390E) != null) {
            viewGroup.removeView(view);
        }
        abstractComponentCallbacksC0075q.f1419t.t(1);
        if (abstractComponentCallbacksC0075q.f1390E != null) {
            N n2 = abstractComponentCallbacksC0075q.f1398N;
            n2.f();
            if (n2.f1306c.f1478c.compareTo(EnumC0089m.f1471i) >= 0) {
                abstractComponentCallbacksC0075q.f1398N.e(EnumC0088l.ON_DESTROY);
            }
        }
        abstractComponentCallbacksC0075q.f1403a = 1;
        abstractComponentCallbacksC0075q.f1388C = false;
        abstractComponentCallbacksC0075q.u();
        if (!abstractComponentCallbacksC0075q.f1388C) {
            throw new S("Fragment " + abstractComponentCallbacksC0075q + " did not call through to super.onDestroyView()");
        }
        p023o.k kVar = ((W.a) B.i.y(abstractComponentCallbacksC0075q).f24c).f611c;
        if (kVar.f2920c > 0) {
            kVar.b[0].getClass();
            throw new ClassCastException();
        }
        abstractComponentCallbacksC0075q.f1415p = false;
        this.f1295a.u(false);
        abstractComponentCallbacksC0075q.f1389D = null;
        abstractComponentCallbacksC0075q.f1390E = null;
        abstractComponentCallbacksC0075q.f1398N = null;
        androidx.lifecycle.x xVar = abstractComponentCallbacksC0075q.f1399O;
        xVar.getClass();
        androidx.lifecycle.x.a("setValue");
        xVar.g++;
        xVar.f1490e = null;
        xVar.c(null);
        abstractComponentCallbacksC0075q.f1413n = false;
    }

    public final void i() {
        boolean zIsLoggable = Log.isLoggable("FragmentManager", 3);
        AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q = this.f1296c;
        if (zIsLoggable) {
            Log.d("FragmentManager", "movefrom ATTACHED: " + abstractComponentCallbacksC0075q);
        }
        abstractComponentCallbacksC0075q.f1403a = -1;
        abstractComponentCallbacksC0075q.f1388C = false;
        abstractComponentCallbacksC0075q.v();
        if (!abstractComponentCallbacksC0075q.f1388C) {
            throw new S("Fragment " + abstractComponentCallbacksC0075q + " did not call through to super.onDetach()");
        }
        G g = abstractComponentCallbacksC0075q.f1419t;
        if (!g.f1242G) {
            g.k();
            abstractComponentCallbacksC0075q.f1419t = new G();
        }
        this.f1295a.k(false);
        abstractComponentCallbacksC0075q.f1403a = -1;
        abstractComponentCallbacksC0075q.f1418s = null;
        abstractComponentCallbacksC0075q.f1420u = null;
        abstractComponentCallbacksC0075q.f1417r = null;
        if (!abstractComponentCallbacksC0075q.f1411l || abstractComponentCallbacksC0075q.o()) {
            I i2 = (I) this.b.f262d;
            boolean z2 = true;
            if (i2.f1279c.containsKey(abstractComponentCallbacksC0075q.f1406e) && i2.f) {
                z2 = i2.g;
            }
            if (!z2) {
                return;
            }
        }
        if (Log.isLoggable("FragmentManager", 3)) {
            Log.d("FragmentManager", "initState called for fragment: " + abstractComponentCallbacksC0075q);
        }
        abstractComponentCallbacksC0075q.l();
    }

    public final void j() {
        AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q = this.f1296c;
        if (abstractComponentCallbacksC0075q.f1412m && abstractComponentCallbacksC0075q.f1413n && !abstractComponentCallbacksC0075q.f1415p) {
            if (Log.isLoggable("FragmentManager", 3)) {
                Log.d("FragmentManager", "moveto CREATE_VIEW: " + abstractComponentCallbacksC0075q);
            }
            abstractComponentCallbacksC0075q.B(abstractComponentCallbacksC0075q.w(abstractComponentCallbacksC0075q.b), null, abstractComponentCallbacksC0075q.b);
            View view = abstractComponentCallbacksC0075q.f1390E;
            if (view != null) {
                view.setSaveFromParentEnabled(false);
                abstractComponentCallbacksC0075q.f1390E.setTag(R.id.fragment_container_view_tag, abstractComponentCallbacksC0075q);
                if (abstractComponentCallbacksC0075q.f1424y) {
                    abstractComponentCallbacksC0075q.f1390E.setVisibility(8);
                }
                abstractComponentCallbacksC0075q.f1419t.t(2);
                this.f1295a.t(false);
                abstractComponentCallbacksC0075q.f1403a = 2;
            }
        }
    }

    public final void k() {
        ViewGroup viewGroup;
        ViewGroup viewGroup2;
        ViewGroup viewGroup3;
        H0.n nVar = this.b;
        boolean z2 = this.f1297d;
        AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q = this.f1296c;
        if (z2) {
            if (Log.isLoggable("FragmentManager", 2)) {
                Log.v("FragmentManager", "Ignoring re-entrant call to moveToExpectedState() for " + abstractComponentCallbacksC0075q);
                return;
            }
            return;
        }
        try {
            this.f1297d = true;
            boolean z3 = false;
            while (true) {
                int iD = d();
                int i2 = abstractComponentCallbacksC0075q.f1403a;
                if (iD == i2) {
                    if (!z3 && i2 == -1 && abstractComponentCallbacksC0075q.f1411l && !abstractComponentCallbacksC0075q.o()) {
                        if (Log.isLoggable("FragmentManager", 3)) {
                            Log.d("FragmentManager", "Cleaning up state of never attached fragment: " + abstractComponentCallbacksC0075q);
                        }
                        ((I) nVar.f262d).b(abstractComponentCallbacksC0075q);
                        nVar.m(this);
                        if (Log.isLoggable("FragmentManager", 3)) {
                            Log.d("FragmentManager", "initState called for fragment: " + abstractComponentCallbacksC0075q);
                        }
                        abstractComponentCallbacksC0075q.l();
                    }
                    if (abstractComponentCallbacksC0075q.f1393I) {
                        if (abstractComponentCallbacksC0075q.f1390E != null && (viewGroup = abstractComponentCallbacksC0075q.f1389D) != null) {
                            C0067i c0067iF = C0067i.f(viewGroup, abstractComponentCallbacksC0075q.j().C());
                            if (abstractComponentCallbacksC0075q.f1424y) {
                                c0067iF.getClass();
                                if (Log.isLoggable("FragmentManager", 2)) {
                                    Log.v("FragmentManager", "SpecialEffectsController: Enqueuing hide operation for fragment " + abstractComponentCallbacksC0075q);
                                }
                                c0067iF.a(3, 1, this);
                            } else {
                                c0067iF.getClass();
                                if (Log.isLoggable("FragmentManager", 2)) {
                                    Log.v("FragmentManager", "SpecialEffectsController: Enqueuing show operation for fragment " + abstractComponentCallbacksC0075q);
                                }
                                c0067iF.a(2, 1, this);
                            }
                        }
                        G g = abstractComponentCallbacksC0075q.f1417r;
                        if (g != null && abstractComponentCallbacksC0075q.f1410k && G.E(abstractComponentCallbacksC0075q)) {
                            g.f1240D = true;
                        }
                        abstractComponentCallbacksC0075q.f1393I = false;
                        abstractComponentCallbacksC0075q.f1419t.n();
                    }
                    return;
                }
                if (iD <= i2) {
                    switch (i2 - 1) {
                        case -1:
                            i();
                            break;
                        case 0:
                            g();
                            break;
                        case 1:
                            h();
                            abstractComponentCallbacksC0075q.f1403a = 1;
                            break;
                        case 2:
                            abstractComponentCallbacksC0075q.f1413n = false;
                            abstractComponentCallbacksC0075q.f1403a = 2;
                            break;
                        case 3:
                            if (Log.isLoggable("FragmentManager", 3)) {
                                Log.d("FragmentManager", "movefrom ACTIVITY_CREATED: " + abstractComponentCallbacksC0075q);
                            }
                            if (abstractComponentCallbacksC0075q.f1390E != null && abstractComponentCallbacksC0075q.f1404c == null) {
                                o();
                            }
                            if (abstractComponentCallbacksC0075q.f1390E != null && (viewGroup2 = abstractComponentCallbacksC0075q.f1389D) != null) {
                                C0067i c0067iF2 = C0067i.f(viewGroup2, abstractComponentCallbacksC0075q.j().C());
                                c0067iF2.getClass();
                                if (Log.isLoggable("FragmentManager", 2)) {
                                    Log.v("FragmentManager", "SpecialEffectsController: Enqueuing remove operation for fragment " + abstractComponentCallbacksC0075q);
                                }
                                c0067iF2.a(1, 3, this);
                            }
                            abstractComponentCallbacksC0075q.f1403a = 3;
                            break;
                        case 4:
                            q();
                            break;
                        case 5:
                            abstractComponentCallbacksC0075q.f1403a = 5;
                            break;
                        case 6:
                            l();
                            break;
                    }
                } else {
                    switch (i2 + 1) {
                        case 0:
                            c();
                            break;
                        case 1:
                            e();
                            break;
                        case 2:
                            j();
                            f();
                            break;
                        case 3:
                            a();
                            break;
                        case 4:
                            if (abstractComponentCallbacksC0075q.f1390E != null && (viewGroup3 = abstractComponentCallbacksC0075q.f1389D) != null) {
                                C0067i c0067iF3 = C0067i.f(viewGroup3, abstractComponentCallbacksC0075q.j().C());
                                int iB = X.d.b(abstractComponentCallbacksC0075q.f1390E.getVisibility());
                                c0067iF3.getClass();
                                if (Log.isLoggable("FragmentManager", 2)) {
                                    Log.v("FragmentManager", "SpecialEffectsController: Enqueuing add operation for fragment " + abstractComponentCallbacksC0075q);
                                }
                                c0067iF3.a(iB, 2, this);
                            }
                            abstractComponentCallbacksC0075q.f1403a = 4;
                            break;
                        case 5:
                            p();
                            break;
                        case 6:
                            abstractComponentCallbacksC0075q.f1403a = 6;
                            break;
                        case 7:
                            n();
                            break;
                    }
                }
                z3 = true;
            }
        } finally {
            this.f1297d = false;
        }
    }

    public final void l() {
        boolean zIsLoggable = Log.isLoggable("FragmentManager", 3);
        AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q = this.f1296c;
        if (zIsLoggable) {
            Log.d("FragmentManager", "movefrom RESUMED: " + abstractComponentCallbacksC0075q);
        }
        abstractComponentCallbacksC0075q.f1419t.t(5);
        if (abstractComponentCallbacksC0075q.f1390E != null) {
            abstractComponentCallbacksC0075q.f1398N.e(EnumC0088l.ON_PAUSE);
        }
        abstractComponentCallbacksC0075q.f1397M.d(EnumC0088l.ON_PAUSE);
        abstractComponentCallbacksC0075q.f1403a = 6;
        abstractComponentCallbacksC0075q.f1388C = true;
        this.f1295a.l(false);
    }

    public final void m(ClassLoader classLoader) {
        AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q = this.f1296c;
        Bundle bundle = abstractComponentCallbacksC0075q.b;
        if (bundle == null) {
            return;
        }
        bundle.setClassLoader(classLoader);
        abstractComponentCallbacksC0075q.f1404c = abstractComponentCallbacksC0075q.b.getSparseParcelableArray("android:view_state");
        abstractComponentCallbacksC0075q.f1405d = abstractComponentCallbacksC0075q.b.getBundle("android:view_registry_state");
        String string = abstractComponentCallbacksC0075q.b.getString("android:target_state");
        abstractComponentCallbacksC0075q.f1407h = string;
        if (string != null) {
            abstractComponentCallbacksC0075q.f1408i = abstractComponentCallbacksC0075q.b.getInt("android:target_req_state", 0);
        }
        boolean z2 = abstractComponentCallbacksC0075q.b.getBoolean("android:user_visible_hint", true);
        abstractComponentCallbacksC0075q.f1391G = z2;
        if (z2) {
            return;
        }
        abstractComponentCallbacksC0075q.F = true;
    }

    /* JADX WARN: Code duplicated, block: B:19:0x0041  */
    /* JADX WARN: Code duplicated, block: B:21:0x0052  */
    /* JADX WARN: Code duplicated, block: B:22:0x0055  */
    public final void n() {
        boolean zRequestFocus;
        String str;
        boolean zIsLoggable = Log.isLoggable("FragmentManager", 3);
        AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q = this.f1296c;
        if (zIsLoggable) {
            Log.d("FragmentManager", "moveto RESUMED: " + abstractComponentCallbacksC0075q);
        }
        C0074p c0074p = abstractComponentCallbacksC0075q.f1392H;
        View view = c0074p == null ? null : c0074p.f1384k;
        if (view != null) {
            if (view == abstractComponentCallbacksC0075q.f1390E) {
                zRequestFocus = view.requestFocus();
                if (Log.isLoggable("FragmentManager", 2)) {
                    StringBuilder sb = new StringBuilder("requestFocus: Restoring focused view ");
                    sb.append(view);
                    sb.append(" ");
                    if (zRequestFocus) {
                        str = "succeeded";
                    } else {
                        str = "failed";
                    }
                    sb.append(str);
                    sb.append(" on Fragment ");
                    sb.append(abstractComponentCallbacksC0075q);
                    sb.append(" resulting in focused view ");
                    sb.append(abstractComponentCallbacksC0075q.f1390E.findFocus());
                    Log.v("FragmentManager", sb.toString());
                }
            } else {
                ViewParent parent = view.getParent();
                while (true) {
                    if (parent != null) {
                        if (parent == abstractComponentCallbacksC0075q.f1390E) {
                            zRequestFocus = view.requestFocus();
                            if (Log.isLoggable("FragmentManager", 2)) {
                                StringBuilder sb2 = new StringBuilder("requestFocus: Restoring focused view ");
                                sb2.append(view);
                                sb2.append(" ");
                                if (zRequestFocus) {
                                    str = "succeeded";
                                } else {
                                    str = "failed";
                                }
                                sb2.append(str);
                                sb2.append(" on Fragment ");
                                sb2.append(abstractComponentCallbacksC0075q);
                                sb2.append(" resulting in focused view ");
                                sb2.append(abstractComponentCallbacksC0075q.f1390E.findFocus());
                                Log.v("FragmentManager", sb2.toString());
                            }
                        } else {
                            parent = parent.getParent();
                        }
                    }
                }
            }
        }
        abstractComponentCallbacksC0075q.f().f1384k = null;
        abstractComponentCallbacksC0075q.f1419t.J();
        abstractComponentCallbacksC0075q.f1419t.x(true);
        abstractComponentCallbacksC0075q.f1403a = 7;
        abstractComponentCallbacksC0075q.f1388C = true;
        androidx.lifecycle.t tVar = abstractComponentCallbacksC0075q.f1397M;
        EnumC0088l enumC0088l = EnumC0088l.ON_RESUME;
        tVar.d(enumC0088l);
        if (abstractComponentCallbacksC0075q.f1390E != null) {
            abstractComponentCallbacksC0075q.f1398N.f1306c.d(enumC0088l);
        }
        G g = abstractComponentCallbacksC0075q.f1419t;
        g.f1241E = false;
        g.F = false;
        g.f1247L.f1282h = false;
        g.t(7);
        this.f1295a.o(false);
        abstractComponentCallbacksC0075q.b = null;
        abstractComponentCallbacksC0075q.f1404c = null;
        abstractComponentCallbacksC0075q.f1405d = null;
    }

    public final void o() {
        AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q = this.f1296c;
        if (abstractComponentCallbacksC0075q.f1390E == null) {
            return;
        }
        if (Log.isLoggable("FragmentManager", 2)) {
            Log.v("FragmentManager", "Saving view state for fragment " + abstractComponentCallbacksC0075q + " with view " + abstractComponentCallbacksC0075q.f1390E);
        }
        SparseArray<Parcelable> sparseArray = new SparseArray<>();
        abstractComponentCallbacksC0075q.f1390E.saveHierarchyState(sparseArray);
        if (sparseArray.size() > 0) {
            abstractComponentCallbacksC0075q.f1404c = sparseArray;
        }
        Bundle bundle = new Bundle();
        abstractComponentCallbacksC0075q.f1398N.f1307d.c(bundle);
        if (bundle.isEmpty()) {
            return;
        }
        abstractComponentCallbacksC0075q.f1405d = bundle;
    }

    public final void p() {
        boolean zIsLoggable = Log.isLoggable("FragmentManager", 3);
        AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q = this.f1296c;
        if (zIsLoggable) {
            Log.d("FragmentManager", "moveto STARTED: " + abstractComponentCallbacksC0075q);
        }
        abstractComponentCallbacksC0075q.f1419t.J();
        abstractComponentCallbacksC0075q.f1419t.x(true);
        abstractComponentCallbacksC0075q.f1403a = 5;
        abstractComponentCallbacksC0075q.f1388C = false;
        abstractComponentCallbacksC0075q.y();
        if (!abstractComponentCallbacksC0075q.f1388C) {
            throw new S("Fragment " + abstractComponentCallbacksC0075q + " did not call through to super.onStart()");
        }
        androidx.lifecycle.t tVar = abstractComponentCallbacksC0075q.f1397M;
        EnumC0088l enumC0088l = EnumC0088l.ON_START;
        tVar.d(enumC0088l);
        if (abstractComponentCallbacksC0075q.f1390E != null) {
            abstractComponentCallbacksC0075q.f1398N.f1306c.d(enumC0088l);
        }
        G g = abstractComponentCallbacksC0075q.f1419t;
        g.f1241E = false;
        g.F = false;
        g.f1247L.f1282h = false;
        g.t(5);
        this.f1295a.r(false);
    }

    public final void q() {
        boolean zIsLoggable = Log.isLoggable("FragmentManager", 3);
        AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q = this.f1296c;
        if (zIsLoggable) {
            Log.d("FragmentManager", "movefrom STARTED: " + abstractComponentCallbacksC0075q);
        }
        G g = abstractComponentCallbacksC0075q.f1419t;
        g.F = true;
        g.f1247L.f1282h = true;
        g.t(4);
        if (abstractComponentCallbacksC0075q.f1390E != null) {
            abstractComponentCallbacksC0075q.f1398N.e(EnumC0088l.ON_STOP);
        }
        abstractComponentCallbacksC0075q.f1397M.d(EnumC0088l.ON_STOP);
        abstractComponentCallbacksC0075q.f1403a = 4;
        abstractComponentCallbacksC0075q.f1388C = false;
        abstractComponentCallbacksC0075q.z();
        if (abstractComponentCallbacksC0075q.f1388C) {
            this.f1295a.s(false);
            return;
        }
        throw new S("Fragment " + abstractComponentCallbacksC0075q + " did not call through to super.onStop()");
    }

    public L(B.i iVar, H0.n nVar, ClassLoader classLoader, A a2, K k2) {
        this.f1295a = iVar;
        this.b = nVar;
        AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075qA = a2.a(k2.g);
        Bundle bundle = k2.f1291p;
        if (bundle != null) {
            bundle.setClassLoader(classLoader);
        }
        abstractComponentCallbacksC0075qA.G(bundle);
        abstractComponentCallbacksC0075qA.f1406e = k2.f1283h;
        abstractComponentCallbacksC0075qA.f1412m = k2.f1284i;
        abstractComponentCallbacksC0075qA.f1414o = true;
        abstractComponentCallbacksC0075qA.f1421v = k2.f1285j;
        abstractComponentCallbacksC0075qA.f1422w = k2.f1286k;
        abstractComponentCallbacksC0075qA.f1423x = k2.f1287l;
        abstractComponentCallbacksC0075qA.f1386A = k2.f1288m;
        abstractComponentCallbacksC0075qA.f1411l = k2.f1289n;
        abstractComponentCallbacksC0075qA.f1425z = k2.f1290o;
        abstractComponentCallbacksC0075qA.f1424y = k2.f1292q;
        abstractComponentCallbacksC0075qA.f1396L = EnumC0089m.values()[k2.f1293r];
        Bundle bundle2 = k2.f1294s;
        if (bundle2 != null) {
            abstractComponentCallbacksC0075qA.b = bundle2;
        } else {
            abstractComponentCallbacksC0075qA.b = new Bundle();
        }
        this.f1296c = abstractComponentCallbacksC0075qA;
        if (Log.isLoggable("FragmentManager", 2)) {
            Log.v("FragmentManager", "Instantiated fragment " + abstractComponentCallbacksC0075qA);
        }
    }

    public L(B.i iVar, H0.n nVar, AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q, K k2) {
        this.f1295a = iVar;
        this.b = nVar;
        this.f1296c = abstractComponentCallbacksC0075q;
        abstractComponentCallbacksC0075q.f1404c = null;
        abstractComponentCallbacksC0075q.f1405d = null;
        abstractComponentCallbacksC0075q.f1416q = 0;
        abstractComponentCallbacksC0075q.f1413n = false;
        abstractComponentCallbacksC0075q.f1410k = false;
        AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q2 = abstractComponentCallbacksC0075q.g;
        abstractComponentCallbacksC0075q.f1407h = abstractComponentCallbacksC0075q2 != null ? abstractComponentCallbacksC0075q2.f1406e : null;
        abstractComponentCallbacksC0075q.g = null;
        Bundle bundle = k2.f1294s;
        if (bundle != null) {
            abstractComponentCallbacksC0075q.b = bundle;
        } else {
            abstractComponentCallbacksC0075q.b = new Bundle();
        }
    }
}
