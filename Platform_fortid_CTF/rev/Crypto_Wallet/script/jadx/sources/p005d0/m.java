package p005d0;

import F0.e;
import H0.n;
import K.B;
import K.J;
import K.N;
import android.animation.Animator;
import android.animation.TimeInterpolator;
import android.util.SparseArray;
import android.util.SparseIntArray;
import android.view.View;
import android.view.ViewGroup;
import android.view.WindowId;
import android.widget.FrameLayout;
import android.widget.ListView;
import java.util.ArrayList;
import java.util.HashMap;
import java.util.Iterator;
import java.util.WeakHashMap;
import p023o.f;
import p023o.h;
import p023o.i;
import p025p.a;

/* JADX INFO: loaded from: classes.dex */
public abstract class m implements Cloneable {

    /* JADX INFO: renamed from: w, reason: collision with root package name */
    public static final Animator[] f2042w = new Animator[0];

    /* JADX INFO: renamed from: x, reason: collision with root package name */
    public static final int[] f2043x = {2, 1, 3, 4};

    /* JADX INFO: renamed from: y, reason: collision with root package name */
    public static final e f2044y = new e(22);

    /* JADX INFO: renamed from: z, reason: collision with root package name */
    public static final ThreadLocal f2045z = new ThreadLocal();

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public ArrayList f2053k;

    /* JADX INFO: renamed from: l, reason: collision with root package name */
    public ArrayList f2054l;

    /* JADX INFO: renamed from: m, reason: collision with root package name */
    public k[] f2055m;

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final String f2046a = getClass().getName();
    public long b = -1;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public long f2047c = -1;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public TimeInterpolator f2048d = null;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public final ArrayList f2049e = new ArrayList();
    public final ArrayList f = new ArrayList();
    public n g = new n(4);

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public n f2050h = new n(4);

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public C0090a f2051i = null;

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public final int[] f2052j = f2043x;

    /* JADX INFO: renamed from: n, reason: collision with root package name */
    public final ArrayList f2056n = new ArrayList();

    /* JADX INFO: renamed from: o, reason: collision with root package name */
    public Animator[] f2057o = f2042w;

    /* JADX INFO: renamed from: p, reason: collision with root package name */
    public int f2058p = 0;

    /* JADX INFO: renamed from: q, reason: collision with root package name */
    public boolean f2059q = false;

    /* JADX INFO: renamed from: r, reason: collision with root package name */
    public boolean f2060r = false;

    /* JADX INFO: renamed from: s, reason: collision with root package name */
    public m f2061s = null;

    /* JADX INFO: renamed from: t, reason: collision with root package name */
    public ArrayList f2062t = null;

    /* JADX INFO: renamed from: u, reason: collision with root package name */
    public ArrayList f2063u = new ArrayList();

    /* JADX INFO: renamed from: v, reason: collision with root package name */
    public e f2064v = f2044y;

    public static void b(n nVar, View view, u uVar) {
        ((f) nVar.f260a).put(view, uVar);
        int id = view.getId();
        if (id >= 0) {
            SparseArray sparseArray = (SparseArray) nVar.b;
            if (sparseArray.indexOfKey(id) >= 0) {
                sparseArray.put(id, null);
            } else {
                sparseArray.put(id, view);
            }
        }
        WeakHashMap weakHashMap = J.f401a;
        String strF = B.f(view);
        if (strF != null) {
            f fVar = (f) nVar.f262d;
            if (fVar.containsKey(strF)) {
                fVar.put(strF, null);
            } else {
                fVar.put(strF, view);
            }
        }
        if (view.getParent() instanceof ListView) {
            ListView listView = (ListView) view.getParent();
            if (listView.getAdapter().hasStableIds()) {
                long itemIdAtPosition = listView.getItemIdAtPosition(listView.getPositionForView(view));
                h hVar = (h) nVar.f261c;
                if (hVar.f2913a) {
                    int i2 = hVar.f2915d;
                    long[] jArr = hVar.b;
                    Object[] objArr = hVar.f2914c;
                    int i3 = 0;
                    for (int i4 = 0; i4 < i2; i4++) {
                        Object obj = objArr[i4];
                        if (obj != i.f2916a) {
                            if (i4 != i3) {
                                jArr[i3] = jArr[i4];
                                objArr[i3] = obj;
                                objArr[i4] = null;
                            }
                            i3++;
                        }
                    }
                    hVar.f2913a = false;
                    hVar.f2915d = i3;
                }
                if (a.b(hVar.b, hVar.f2915d, itemIdAtPosition) < 0) {
                    view.setHasTransientState(true);
                    hVar.d(itemIdAtPosition, view);
                    return;
                }
                View view2 = (View) hVar.b(itemIdAtPosition);
                if (view2 != null) {
                    view2.setHasTransientState(false);
                    hVar.d(itemIdAtPosition, null);
                }
            }
        }
    }

    public static f p() {
        ThreadLocal threadLocal = f2045z;
        f fVar = (f) threadLocal.get();
        if (fVar != null) {
            return fVar;
        }
        f fVar2 = new f(0);
        threadLocal.set(fVar2);
        return fVar2;
    }

    public static boolean u(u uVar, u uVar2, String str) {
        Object obj = uVar.f2071a.get(str);
        Object obj2 = uVar2.f2071a.get(str);
        if (obj == null && obj2 == null) {
            return false;
        }
        if (obj == null || obj2 == null) {
            return true;
        }
        return !obj.equals(obj2);
    }

    public void A(long j2) {
        this.f2047c = j2;
    }

    public void B(P.e eVar) {
    }

    public void C(TimeInterpolator timeInterpolator) {
        this.f2048d = timeInterpolator;
    }

    public void D(e eVar) {
        if (eVar == null) {
            this.f2064v = f2044y;
        } else {
            this.f2064v = eVar;
        }
    }

    public void E() {
    }

    public void F(long j2) {
        this.b = j2;
    }

    public final void G() {
        if (this.f2058p == 0) {
            v(this, l.f2038a);
            this.f2060r = false;
        }
        this.f2058p++;
    }

    public String H(String str) {
        StringBuilder sb = new StringBuilder(str);
        sb.append(getClass().getSimpleName());
        sb.append("@");
        sb.append(Integer.toHexString(hashCode()));
        sb.append(": ");
        if (this.f2047c != -1) {
            sb.append("dur(");
            sb.append(this.f2047c);
            sb.append(") ");
        }
        if (this.b != -1) {
            sb.append("dly(");
            sb.append(this.b);
            sb.append(") ");
        }
        if (this.f2048d != null) {
            sb.append("interp(");
            sb.append(this.f2048d);
            sb.append(") ");
        }
        ArrayList arrayList = this.f2049e;
        int size = arrayList.size();
        ArrayList arrayList2 = this.f;
        if (size > 0 || arrayList2.size() > 0) {
            sb.append("tgts(");
            if (arrayList.size() > 0) {
                for (int i2 = 0; i2 < arrayList.size(); i2++) {
                    if (i2 > 0) {
                        sb.append(", ");
                    }
                    sb.append(arrayList.get(i2));
                }
            }
            if (arrayList2.size() > 0) {
                for (int i3 = 0; i3 < arrayList2.size(); i3++) {
                    if (i3 > 0) {
                        sb.append(", ");
                    }
                    sb.append(arrayList2.get(i3));
                }
            }
            sb.append(")");
        }
        return sb.toString();
    }

    public void a(k kVar) {
        if (this.f2062t == null) {
            this.f2062t = new ArrayList();
        }
        this.f2062t.add(kVar);
    }

    public void c() {
        ArrayList arrayList = this.f2056n;
        int size = arrayList.size();
        Animator[] animatorArr = (Animator[]) arrayList.toArray(this.f2057o);
        this.f2057o = f2042w;
        for (int i2 = size - 1; i2 >= 0; i2--) {
            Animator animator = animatorArr[i2];
            animatorArr[i2] = null;
            animator.cancel();
        }
        this.f2057o = animatorArr;
        v(this, l.f2039c);
    }

    public abstract void d(u uVar);

    public final void e(View view, boolean z2) {
        if (view == null) {
            return;
        }
        view.getId();
        if (view.getParent() instanceof ViewGroup) {
            u uVar = new u(view);
            if (z2) {
                g(uVar);
            } else {
                d(uVar);
            }
            uVar.f2072c.add(this);
            f(uVar);
            if (z2) {
                b(this.g, view, uVar);
            } else {
                b(this.f2050h, view, uVar);
            }
        }
        if (view instanceof ViewGroup) {
            ViewGroup viewGroup = (ViewGroup) view;
            for (int i2 = 0; i2 < viewGroup.getChildCount(); i2++) {
                e(viewGroup.getChildAt(i2), z2);
            }
        }
    }

    public void f(u uVar) {
    }

    public abstract void g(u uVar);

    public final void h(FrameLayout frameLayout, boolean z2) {
        i(z2);
        ArrayList arrayList = this.f2049e;
        int size = arrayList.size();
        ArrayList arrayList2 = this.f;
        if (size <= 0 && arrayList2.size() <= 0) {
            e(frameLayout, z2);
            return;
        }
        for (int i2 = 0; i2 < arrayList.size(); i2++) {
            View viewFindViewById = frameLayout.findViewById(((Integer) arrayList.get(i2)).intValue());
            if (viewFindViewById != null) {
                u uVar = new u(viewFindViewById);
                if (z2) {
                    g(uVar);
                } else {
                    d(uVar);
                }
                uVar.f2072c.add(this);
                f(uVar);
                if (z2) {
                    b(this.g, viewFindViewById, uVar);
                } else {
                    b(this.f2050h, viewFindViewById, uVar);
                }
            }
        }
        for (int i3 = 0; i3 < arrayList2.size(); i3++) {
            View view = (View) arrayList2.get(i3);
            u uVar2 = new u(view);
            if (z2) {
                g(uVar2);
            } else {
                d(uVar2);
            }
            uVar2.f2072c.add(this);
            f(uVar2);
            if (z2) {
                b(this.g, view, uVar2);
            } else {
                b(this.f2050h, view, uVar2);
            }
        }
    }

    public final void i(boolean z2) {
        if (z2) {
            ((f) this.g.f260a).clear();
            ((SparseArray) this.g.b).clear();
            ((h) this.g.f261c).a();
        } else {
            ((f) this.f2050h.f260a).clear();
            ((SparseArray) this.f2050h.b).clear();
            ((h) this.f2050h.f261c).a();
        }
    }

    @Override // 
    /* JADX INFO: renamed from: j */
    public m clone() {
        try {
            m mVar = (m) super.clone();
            mVar.f2063u = new ArrayList();
            mVar.g = new n(4);
            mVar.f2050h = new n(4);
            mVar.f2053k = null;
            mVar.f2054l = null;
            mVar.f2061s = this;
            mVar.f2062t = null;
            return mVar;
        } catch (CloneNotSupportedException e2) {
            throw new RuntimeException(e2);
        }
    }

    public Animator k(FrameLayout frameLayout, u uVar, u uVar2) {
        return null;
    }

    public void l(FrameLayout frameLayout, n nVar, n nVar2, ArrayList arrayList, ArrayList arrayList2) {
        int i2;
        View view;
        u uVar;
        Animator animator;
        u uVar2;
        f fVarP = p();
        SparseIntArray sparseIntArray = new SparseIntArray();
        int size = arrayList.size();
        o().getClass();
        int i3 = 0;
        while (i3 < size) {
            u uVar3 = (u) arrayList.get(i3);
            u uVar4 = (u) arrayList2.get(i3);
            if (uVar3 != null && !uVar3.f2072c.contains(this)) {
                uVar3 = null;
            }
            if (uVar4 != null && !uVar4.f2072c.contains(this)) {
                uVar4 = null;
            }
            if ((uVar3 != null || uVar4 != null) && (uVar3 == null || uVar4 == null || s(uVar3, uVar4))) {
                Animator animatorK = k(frameLayout, uVar3, uVar4);
                if (animatorK != null) {
                    String str = this.f2046a;
                    if (uVar4 != null) {
                        String[] strArrQ = q();
                        view = uVar4.b;
                        if (strArrQ != null && strArrQ.length > 0) {
                            uVar2 = new u(view);
                            u uVar5 = (u) ((f) nVar2.f260a).get(view);
                            i2 = size;
                            if (uVar5 != null) {
                                int i4 = 0;
                                while (i4 < strArrQ.length) {
                                    HashMap map = uVar2.f2071a;
                                    String str2 = strArrQ[i4];
                                    map.put(str2, uVar5.f2071a.get(str2));
                                    i4++;
                                    strArrQ = strArrQ;
                                }
                            }
                            int i5 = fVarP.f2918i;
                            int i6 = 0;
                            while (true) {
                                if (i6 >= i5) {
                                    animator = animatorK;
                                    break;
                                }
                                j jVar = (j) fVarP.get((Animator) fVarP.f(i6));
                                if (jVar.f2035c != null && jVar.f2034a == view && jVar.b.equals(str) && jVar.f2035c.equals(uVar2)) {
                                    animator = null;
                                    break;
                                }
                                i6++;
                            }
                        } else {
                            i2 = size;
                            animator = animatorK;
                            uVar2 = null;
                        }
                        animatorK = animator;
                        uVar = uVar2;
                    } else {
                        i2 = size;
                        view = uVar3.b;
                        uVar = null;
                    }
                    if (animatorK != null) {
                        WindowId windowId = frameLayout.getWindowId();
                        j jVar2 = new j();
                        jVar2.f2034a = view;
                        jVar2.b = str;
                        jVar2.f2035c = uVar;
                        jVar2.f2036d = windowId;
                        jVar2.f2037e = this;
                        jVar2.f = animatorK;
                        fVarP.put(animatorK, jVar2);
                        this.f2063u.add(animatorK);
                    }
                }
                i3++;
                size = i2;
            }
            i2 = size;
            i3++;
            size = i2;
        }
        if (sparseIntArray.size() != 0) {
            for (int i7 = 0; i7 < sparseIntArray.size(); i7++) {
                j jVar3 = (j) fVarP.get((Animator) this.f2063u.get(sparseIntArray.keyAt(i7)));
                jVar3.f.setStartDelay(jVar3.f.getStartDelay() + (((long) sparseIntArray.valueAt(i7)) - Long.MAX_VALUE));
            }
        }
    }

    public final void m() {
        int i2 = this.f2058p - 1;
        this.f2058p = i2;
        if (i2 == 0) {
            v(this, l.b);
            for (int i3 = 0; i3 < ((h) this.g.f261c).e(); i3++) {
                View view = (View) ((h) this.g.f261c).f(i3);
                if (view != null) {
                    view.setHasTransientState(false);
                }
            }
            for (int i4 = 0; i4 < ((h) this.f2050h.f261c).e(); i4++) {
                View view2 = (View) ((h) this.f2050h.f261c).f(i4);
                if (view2 != null) {
                    view2.setHasTransientState(false);
                }
            }
            this.f2060r = true;
        }
    }

    public final u n(View view, boolean z2) {
        C0090a c0090a = this.f2051i;
        if (c0090a != null) {
            return c0090a.n(view, z2);
        }
        ArrayList arrayList = z2 ? this.f2053k : this.f2054l;
        if (arrayList == null) {
            return null;
        }
        int size = arrayList.size();
        int i2 = 0;
        while (true) {
            if (i2 >= size) {
                i2 = -1;
                break;
            }
            u uVar = (u) arrayList.get(i2);
            if (uVar == null) {
                return null;
            }
            if (uVar.b == view) {
                break;
            }
            i2++;
        }
        if (i2 >= 0) {
            return (u) (z2 ? this.f2054l : this.f2053k).get(i2);
        }
        return null;
    }

    public final m o() {
        C0090a c0090a = this.f2051i;
        return c0090a != null ? c0090a.o() : this;
    }

    public String[] q() {
        return null;
    }

    public final u r(View view, boolean z2) {
        C0090a c0090a = this.f2051i;
        if (c0090a != null) {
            return c0090a.r(view, z2);
        }
        return (u) ((f) (z2 ? this.g : this.f2050h).f260a).get(view);
    }

    public boolean s(u uVar, u uVar2) {
        if (uVar == null || uVar2 == null) {
            return false;
        }
        String[] strArrQ = q();
        if (strArrQ == null) {
            Iterator it = uVar.f2071a.keySet().iterator();
            while (it.hasNext()) {
                if (u(uVar, uVar2, (String) it.next())) {
                }
            }
            return false;
        }
        for (String str : strArrQ) {
            if (!u(uVar, uVar2, str)) {
            }
        }
        return false;
        return true;
    }

    public final boolean t(View view) {
        int id = view.getId();
        ArrayList arrayList = this.f2049e;
        int size = arrayList.size();
        ArrayList arrayList2 = this.f;
        return (size == 0 && arrayList2.size() == 0) || arrayList.contains(Integer.valueOf(id)) || arrayList2.contains(view);
    }

    public final String toString() {
        return H("");
    }

    public final void v(m mVar, l lVar) {
        m mVar2 = this.f2061s;
        if (mVar2 != null) {
            mVar2.v(mVar, lVar);
        }
        ArrayList arrayList = this.f2062t;
        if (arrayList == null || arrayList.isEmpty()) {
            return;
        }
        int size = this.f2062t.size();
        k[] kVarArr = this.f2055m;
        if (kVarArr == null) {
            kVarArr = new k[size];
        }
        this.f2055m = null;
        k[] kVarArr2 = (k[]) this.f2062t.toArray(kVarArr);
        for (int i2 = 0; i2 < size; i2++) {
            lVar.a(kVarArr2[i2], mVar);
            kVarArr2[i2] = null;
        }
        this.f2055m = kVarArr2;
    }

    public void w(ViewGroup viewGroup) {
        if (this.f2060r) {
            return;
        }
        ArrayList arrayList = this.f2056n;
        int size = arrayList.size();
        Animator[] animatorArr = (Animator[]) arrayList.toArray(this.f2057o);
        this.f2057o = f2042w;
        for (int i2 = size - 1; i2 >= 0; i2--) {
            Animator animator = animatorArr[i2];
            animatorArr[i2] = null;
            animator.pause();
        }
        this.f2057o = animatorArr;
        v(this, l.f2040d);
        this.f2059q = true;
    }

    public m x(k kVar) {
        m mVar;
        ArrayList arrayList = this.f2062t;
        if (arrayList == null) {
            return this;
        }
        if (!arrayList.remove(kVar) && (mVar = this.f2061s) != null) {
            mVar.x(kVar);
        }
        if (this.f2062t.size() == 0) {
            this.f2062t = null;
        }
        return this;
    }

    public void y(FrameLayout frameLayout) {
        if (this.f2059q) {
            if (!this.f2060r) {
                ArrayList arrayList = this.f2056n;
                int size = arrayList.size();
                Animator[] animatorArr = (Animator[]) arrayList.toArray(this.f2057o);
                this.f2057o = f2042w;
                for (int i2 = size - 1; i2 >= 0; i2--) {
                    Animator animator = animatorArr[i2];
                    animatorArr[i2] = null;
                    animator.resume();
                }
                this.f2057o = animatorArr;
                v(this, l.f2041e);
            }
            this.f2059q = false;
        }
    }

    public void z() {
        G();
        f fVarP = p();
        for (Animator animator : this.f2063u) {
            if (fVarP.containsKey(animator)) {
                G();
                if (animator != null) {
                    animator.addListener(new N(this, fVarP));
                    long j2 = this.f2047c;
                    if (j2 >= 0) {
                        animator.setDuration(j2);
                    }
                    long j3 = this.b;
                    if (j3 >= 0) {
                        animator.setStartDelay(animator.getStartDelay() + j3);
                    }
                    TimeInterpolator timeInterpolator = this.f2048d;
                    if (timeInterpolator != null) {
                        animator.setInterpolator(timeInterpolator);
                    }
                    animator.addListener(new I0.m(2, this));
                    animator.start();
                }
            }
        }
        this.f2063u.clear();
        m();
    }
}
