package androidx.fragment.app;

import android.util.Log;
import android.view.View;
import java.util.ArrayList;
import java.util.HashSet;
import java.util.Iterator;

/* JADX INFO: loaded from: classes.dex */
public final class Q {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public int f1311a;
    public int b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final AbstractComponentCallbacksC0075q f1312c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public final ArrayList f1313d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public final HashSet f1314e;
    public boolean f;
    public boolean g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public final L f1315h;

    public Q(int i2, int i3, L l2, G.d dVar) {
        AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q = l2.f1296c;
        this.f1313d = new ArrayList();
        this.f1314e = new HashSet();
        this.f = false;
        this.g = false;
        this.f1311a = i2;
        this.b = i3;
        this.f1312c = abstractComponentCallbacksC0075q;
        dVar.a(new C.g(19, this));
        this.f1315h = l2;
    }

    public final void a() {
        if (this.f) {
            return;
        }
        this.f = true;
        if (this.f1314e.isEmpty()) {
            b();
            return;
        }
        for (G.d dVar : new ArrayList(this.f1314e)) {
            synchronized (dVar) {
                try {
                    if (!dVar.f170a) {
                        dVar.f170a = true;
                        dVar.f171c = true;
                        G.c cVar = dVar.b;
                        if (cVar != null) {
                            try {
                                cVar.q();
                            } catch (Throwable th) {
                                synchronized (dVar) {
                                    dVar.f171c = false;
                                    dVar.notifyAll();
                                    throw th;
                                }
                            }
                        }
                        synchronized (dVar) {
                            dVar.f171c = false;
                            dVar.notifyAll();
                        }
                    }
                } catch (Throwable th2) {
                    throw th2;
                }
            }
        }
    }

    public final void b() {
        if (!this.g) {
            if (Log.isLoggable("FragmentManager", 2)) {
                Log.v("FragmentManager", "SpecialEffectsController: " + this + " has called complete.");
            }
            this.g = true;
            Iterator it = this.f1313d.iterator();
            while (it.hasNext()) {
                ((Runnable) it.next()).run();
            }
        }
        this.f1315h.k();
    }

    public final void c(int i2, int i3) {
        int iA = p030s.h.a(i3);
        AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q = this.f1312c;
        if (iA == 0) {
            if (this.f1311a != 1) {
                if (Log.isLoggable("FragmentManager", 2)) {
                    Log.v("FragmentManager", "SpecialEffectsController: For fragment " + abstractComponentCallbacksC0075q + " mFinalState = " + X.d.h(this.f1311a) + " -> " + X.d.h(i2) + ". ");
                }
                this.f1311a = i2;
                return;
            }
            return;
        }
        if (iA == 1) {
            if (this.f1311a == 1) {
                if (Log.isLoggable("FragmentManager", 2)) {
                    Log.v("FragmentManager", "SpecialEffectsController: For fragment " + abstractComponentCallbacksC0075q + " mFinalState = REMOVED -> VISIBLE. mLifecycleImpact = " + X.d.g(this.b) + " to ADDING.");
                }
                this.f1311a = 2;
                this.b = 2;
                return;
            }
            return;
        }
        if (iA != 2) {
            return;
        }
        if (Log.isLoggable("FragmentManager", 2)) {
            Log.v("FragmentManager", "SpecialEffectsController: For fragment " + abstractComponentCallbacksC0075q + " mFinalState = " + X.d.h(this.f1311a) + " -> REMOVED. mLifecycleImpact  = " + X.d.g(this.b) + " to REMOVING.");
        }
        this.f1311a = 1;
        this.b = 3;
    }

    public final void d() {
        int i2 = this.b;
        L l2 = this.f1315h;
        if (i2 != 2) {
            if (i2 == 3) {
                AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q = l2.f1296c;
                View viewD = abstractComponentCallbacksC0075q.D();
                if (Log.isLoggable("FragmentManager", 2)) {
                    Log.v("FragmentManager", "Clearing focus " + viewD.findFocus() + " on view " + viewD + " for Fragment " + abstractComponentCallbacksC0075q);
                }
                viewD.clearFocus();
                return;
            }
            return;
        }
        AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q2 = l2.f1296c;
        View viewFindFocus = abstractComponentCallbacksC0075q2.f1390E.findFocus();
        if (viewFindFocus != null) {
            abstractComponentCallbacksC0075q2.f().f1384k = viewFindFocus;
            if (Log.isLoggable("FragmentManager", 2)) {
                Log.v("FragmentManager", "requestFocus: Saved focused view " + viewFindFocus + " for Fragment " + abstractComponentCallbacksC0075q2);
            }
        }
        View viewD2 = this.f1312c.D();
        if (viewD2.getParent() == null) {
            l2.b();
            viewD2.setAlpha(0.0f);
        }
        if (viewD2.getAlpha() == 0.0f && viewD2.getVisibility() == 0) {
            viewD2.setVisibility(4);
        }
        C0074p c0074p = abstractComponentCallbacksC0075q2.f1392H;
        viewD2.setAlpha(c0074p == null ? 1.0f : c0074p.f1383j);
    }

    public final String toString() {
        return "Operation {" + Integer.toHexString(System.identityHashCode(this)) + "} {mFinalState = " + X.d.h(this.f1311a) + "} {mLifecycleImpact = " + X.d.g(this.b) + "} {mFragment = " + this.f1312c + "}";
    }
}
