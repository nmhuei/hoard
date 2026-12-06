package androidx.fragment.app;

import android.animation.Animator;
import android.content.Context;
import android.util.Log;
import android.view.View;
import android.view.ViewGroup;
import android.view.animation.Animation;
import com.fortid.cryptowallet.R;
import java.util.ArrayList;
import java.util.HashMap;
import java.util.HashSet;
import java.util.Iterator;
import java.util.WeakHashMap;

/* JADX INFO: renamed from: androidx.fragment.app.i, reason: case insensitive filesystem */
/* JADX INFO: loaded from: classes.dex */
public final class C0067i {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final ViewGroup f1356a;
    public final ArrayList b = new ArrayList();

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final ArrayList f1357c = new ArrayList();

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public boolean f1358d = false;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public boolean f1359e = false;

    public C0067i(ViewGroup viewGroup) {
        this.f1356a = viewGroup;
    }

    public static C0067i f(ViewGroup viewGroup, F0.e eVar) {
        Object tag = viewGroup.getTag(R.id.special_effects_controller_view_tag);
        if (tag instanceof C0067i) {
            return (C0067i) tag;
        }
        eVar.getClass();
        C0067i c0067i = new C0067i(viewGroup);
        viewGroup.setTag(R.id.special_effects_controller_view_tag, c0067i);
        return c0067i;
    }

    public final void a(int i2, int i3, L l2) {
        synchronized (this.b) {
            try {
                G.d dVar = new G.d();
                Q qD = d(l2.f1296c);
                if (qD != null) {
                    qD.c(i2, i3);
                    return;
                }
                Q q2 = new Q(i2, i3, l2, dVar);
                this.b.add(q2);
                q2.f1313d.add(new P(this, q2, 0));
                q2.f1313d.add(new P(this, q2, 1));
            } catch (Throwable th) {
                throw th;
            }
        }
    }

    public final void b(ArrayList arrayList, boolean z2) {
        Iterator it;
        Iterator it2 = arrayList.iterator();
        Q q2 = null;
        Q q3 = null;
        while (it2.hasNext()) {
            Q q4 = (Q) it2.next();
            int iC = X.d.c(q4.f1312c.f1390E);
            int iA = p030s.h.a(q4.f1311a);
            if (iA != 0) {
                if (iA != 1) {
                    if (iA == 2 || iA == 3) {
                    }
                } else if (iC != 2) {
                    q3 = q4;
                }
            }
            if (iC == 2 && q2 == null) {
                q2 = q4;
            }
        }
        if (Log.isLoggable("FragmentManager", 2)) {
            Log.v("FragmentManager", "Executing operations from " + q2 + " to " + q3);
        }
        ArrayList arrayList2 = new ArrayList();
        ArrayList<C0066h> arrayList3 = new ArrayList();
        ArrayList<Q> arrayList4 = new ArrayList(arrayList);
        AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q = ((Q) arrayList.get(arrayList.size() - 1)).f1312c;
        Iterator it3 = arrayList.iterator();
        while (it3.hasNext()) {
            C0074p c0074p = ((Q) it3.next()).f1312c.f1392H;
            C0074p c0074p2 = abstractComponentCallbacksC0075q.f1392H;
            c0074p.b = c0074p2.b;
            c0074p.f1378c = c0074p2.f1378c;
            c0074p.f1379d = c0074p2.f1379d;
            c0074p.f1380e = c0074p2.f1380e;
        }
        Iterator it4 = arrayList.iterator();
        while (true) {
            boolean z3 = false;
            if (!it4.hasNext()) {
                break;
            }
            Q q5 = (Q) it4.next();
            G.d dVar = new G.d();
            q5.d();
            HashSet hashSet = q5.f1314e;
            hashSet.add(dVar);
            C0064f c0064f = new C0064f(q5, dVar);
            c0064f.f1353d = false;
            c0064f.f1352c = z2;
            arrayList2.add(c0064f);
            G.d dVar2 = new G.d();
            q5.d();
            hashSet.add(dVar2);
            if (!z2 ? q5 == q3 : q5 == q2) {
                z3 = true;
            }
            C0066h c0066h = new C0066h(q5, dVar2);
            int i2 = q5.f1311a;
            AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q2 = q5.f1312c;
            if (i2 == 2) {
                if (z2) {
                    C0074p c0074p3 = abstractComponentCallbacksC0075q2.f1392H;
                } else {
                    abstractComponentCallbacksC0075q2.getClass();
                }
                if (z2) {
                    C0074p c0074p4 = abstractComponentCallbacksC0075q2.f1392H;
                } else {
                    C0074p c0074p5 = abstractComponentCallbacksC0075q2.f1392H;
                }
            } else if (z2) {
                C0074p c0074p6 = abstractComponentCallbacksC0075q2.f1392H;
            } else {
                abstractComponentCallbacksC0075q2.getClass();
            }
            if (z3) {
                if (z2) {
                    C0074p c0074p7 = abstractComponentCallbacksC0075q2.f1392H;
                } else {
                    abstractComponentCallbacksC0075q2.getClass();
                }
            }
            arrayList3.add(c0066h);
            q5.f1313d.add(new H.p(this, arrayList4, q5));
        }
        HashMap map = new HashMap();
        Iterator it5 = arrayList3.iterator();
        while (it5.hasNext()) {
            Q q6 = (Q) ((C0066h) it5.next()).f1355a;
            X.d.c(q6.f1312c.f1390E);
            int i3 = q6.f1311a;
        }
        for (C0066h c0066h2 : arrayList3) {
            map.put((Q) c0066h2.f1355a, Boolean.FALSE);
            c0066h2.d();
        }
        boolean zContainsValue = map.containsValue(Boolean.TRUE);
        ViewGroup viewGroup = this.f1356a;
        Context context = viewGroup.getContext();
        ArrayList<C0064f> arrayList5 = new ArrayList();
        Iterator it6 = arrayList2.iterator();
        boolean z4 = false;
        while (it6.hasNext()) {
            C0064f c0064f2 = (C0064f) it6.next();
            Q q7 = (Q) c0064f2.f1355a;
            int iC2 = X.d.c(q7.f1312c.f1390E);
            int i4 = q7.f1311a;
            if (iC2 != i4) {
                it = it6;
                if (iC2 == 2 || i4 == 2) {
                    B.i iVarJ = c0064f2.j(context);
                    if (iVarJ == null) {
                        c0064f2.d();
                    } else {
                        Animator animator = (Animator) iVarJ.f24c;
                        if (animator == null) {
                            arrayList5.add(c0064f2);
                        } else {
                            Q q8 = (Q) c0064f2.f1355a;
                            q3 = q3;
                            boolean zEquals = Boolean.TRUE.equals(map.get(q8));
                            AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q3 = q8.f1312c;
                            if (zEquals) {
                                if (Log.isLoggable("FragmentManager", 2)) {
                                    Log.v("FragmentManager", "Ignoring Animator set on " + abstractComponentCallbacksC0075q3 + " as this Fragment was involved in a Transition.");
                                }
                                c0064f2.d();
                                it6 = it;
                                q3 = q3;
                            } else {
                                boolean z5 = q8.f1311a == 3;
                                if (z5) {
                                    arrayList4.remove(q8);
                                }
                                View view = abstractComponentCallbacksC0075q3.f1390E;
                                viewGroup.startViewTransition(view);
                                animator.addListener(new C0062d(viewGroup, view, z5, q8, c0064f2));
                                animator.setTarget(view);
                                animator.start();
                                if (Log.isLoggable("FragmentManager", 2)) {
                                    Log.v("FragmentManager", "Animator from operation " + q8 + " has started.");
                                }
                                ((G.d) c0064f2.b).a(new B.i(animator, 11, q8));
                                it6 = it;
                                q3 = q3;
                                z4 = true;
                            }
                        }
                    }
                    q3 = q3;
                    it6 = it;
                    q3 = q3;
                }
            } else {
                it = it6;
            }
            c0064f2.d();
            it6 = it;
            q3 = q3;
        }
        Q q9 = q3;
        for (C0064f c0064f3 : arrayList5) {
            Q q10 = (Q) c0064f3.f1355a;
            AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q4 = q10.f1312c;
            if (zContainsValue) {
                if (Log.isLoggable("FragmentManager", 2)) {
                    Log.v("FragmentManager", "Ignoring Animation set on " + abstractComponentCallbacksC0075q4 + " as Animations cannot run alongside Transitions.");
                }
                c0064f3.d();
            } else if (z4) {
                if (Log.isLoggable("FragmentManager", 2)) {
                    Log.v("FragmentManager", "Ignoring Animation set on " + abstractComponentCallbacksC0075q4 + " as Animations cannot run alongside Animators.");
                }
                c0064f3.d();
            } else {
                View view2 = abstractComponentCallbacksC0075q4.f1390E;
                B.i iVarJ2 = c0064f3.j(context);
                iVarJ2.getClass();
                Animation animation = (Animation) iVarJ2.b;
                animation.getClass();
                if (q10.f1311a != 1) {
                    view2.startAnimation(animation);
                    c0064f3.d();
                } else {
                    viewGroup.startViewTransition(view2);
                    t tVar = new t(animation, viewGroup, view2);
                    tVar.setAnimationListener(new AnimationAnimationListenerC0063e(q10, viewGroup, view2, c0064f3));
                    view2.startAnimation(tVar);
                    if (Log.isLoggable("FragmentManager", 2)) {
                        Log.v("FragmentManager", "Animation from operation " + q10 + " has started.");
                    }
                }
                H0.n nVar = new H0.n();
                nVar.f260a = view2;
                nVar.b = viewGroup;
                nVar.f261c = c0064f3;
                nVar.f262d = q10;
                ((G.d) c0064f3.b).a(nVar);
            }
        }
        for (Q q11 : arrayList4) {
            X.d.a(q11.f1312c.f1390E, q11.f1311a);
        }
        arrayList4.clear();
        if (Log.isLoggable("FragmentManager", 2)) {
            Log.v("FragmentManager", "Completed executing operations from " + q2 + " to " + q9);
        }
    }

    public final void c() {
        if (this.f1359e) {
            return;
        }
        ViewGroup viewGroup = this.f1356a;
        WeakHashMap weakHashMap = K.J.f401a;
        if (!viewGroup.isAttachedToWindow()) {
            e();
            this.f1358d = false;
            return;
        }
        synchronized (this.b) {
            try {
                if (!this.b.isEmpty()) {
                    ArrayList<Q> arrayList = new ArrayList(this.f1357c);
                    this.f1357c.clear();
                    for (Q q2 : arrayList) {
                        if (Log.isLoggable("FragmentManager", 2)) {
                            Log.v("FragmentManager", "SpecialEffectsController: Cancelling operation " + q2);
                        }
                        q2.a();
                        if (!q2.g) {
                            this.f1357c.add(q2);
                        }
                    }
                    g();
                    ArrayList arrayList2 = new ArrayList(this.b);
                    this.b.clear();
                    this.f1357c.addAll(arrayList2);
                    if (Log.isLoggable("FragmentManager", 2)) {
                        Log.v("FragmentManager", "SpecialEffectsController: Executing pending operations");
                    }
                    Iterator it = arrayList2.iterator();
                    while (it.hasNext()) {
                        ((Q) it.next()).d();
                    }
                    b(arrayList2, this.f1358d);
                    this.f1358d = false;
                    if (Log.isLoggable("FragmentManager", 2)) {
                        Log.v("FragmentManager", "SpecialEffectsController: Finished executing pending operations");
                    }
                }
            } catch (Throwable th) {
                throw th;
            }
        }
    }

    public final Q d(AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q) {
        for (Q q2 : this.b) {
            if (q2.f1312c.equals(abstractComponentCallbacksC0075q) && !q2.f) {
                return q2;
            }
        }
        return null;
    }

    public final void e() {
        if (Log.isLoggable("FragmentManager", 2)) {
            Log.v("FragmentManager", "SpecialEffectsController: Forcing all operations to complete");
        }
        ViewGroup viewGroup = this.f1356a;
        WeakHashMap weakHashMap = K.J.f401a;
        boolean zIsAttachedToWindow = viewGroup.isAttachedToWindow();
        synchronized (this.b) {
            try {
                g();
                Iterator it = this.b.iterator();
                while (it.hasNext()) {
                    ((Q) it.next()).d();
                }
                for (Q q2 : new ArrayList(this.f1357c)) {
                    if (Log.isLoggable("FragmentManager", 2)) {
                        StringBuilder sb = new StringBuilder();
                        sb.append("SpecialEffectsController: ");
                        sb.append(zIsAttachedToWindow ? "" : "Container " + this.f1356a + " is not attached to window. ");
                        sb.append("Cancelling running operation ");
                        sb.append(q2);
                        Log.v("FragmentManager", sb.toString());
                    }
                    q2.a();
                }
                for (Q q3 : new ArrayList(this.b)) {
                    if (Log.isLoggable("FragmentManager", 2)) {
                        StringBuilder sb2 = new StringBuilder();
                        sb2.append("SpecialEffectsController: ");
                        sb2.append(zIsAttachedToWindow ? "" : "Container " + this.f1356a + " is not attached to window. ");
                        sb2.append("Cancelling pending operation ");
                        sb2.append(q3);
                        Log.v("FragmentManager", sb2.toString());
                    }
                    q3.a();
                }
            } catch (Throwable th) {
                throw th;
            }
        }
    }

    public final void g() {
        for (Q q2 : this.b) {
            if (q2.b == 2) {
                q2.c(X.d.b(q2.f1312c.D().getVisibility()), 1);
            }
        }
    }
}
