package Z;

import K.C0009a;
import K.C0010b;
import K.C0018j;
import K.C0022n;
import android.os.Trace;
import android.util.SparseArray;
import android.view.View;
import android.view.ViewGroup;
import android.view.accessibility.AccessibilityManager;
import androidx.recyclerview.widget.RecyclerView;
import java.lang.ref.WeakReference;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.Collections;
import java.util.List;
import java.util.WeakHashMap;

/* JADX INFO: loaded from: classes.dex */
public final class S {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final ArrayList f678a;
    public ArrayList b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final ArrayList f679c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public final List f680d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public int f681e;
    public int f;
    public Q g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public final /* synthetic */ RecyclerView f682h;

    public S(RecyclerView recyclerView) {
        this.f682h = recyclerView;
        ArrayList arrayList = new ArrayList();
        this.f678a = arrayList;
        this.b = null;
        this.f679c = new ArrayList();
        this.f680d = Collections.unmodifiableList(arrayList);
        this.f681e = 2;
        this.f = 2;
    }

    public final void a(a0 a0Var, boolean z2) {
        RecyclerView.j(a0Var);
        RecyclerView recyclerView = this.f682h;
        c0 c0Var = recyclerView.f1555j0;
        if (c0Var != null) {
            b0 b0Var = c0Var.f729e;
            View view = a0Var.f706a;
            K.J.l(view, b0Var != null ? (C0010b) b0Var.f726e.remove(view) : null);
        }
        if (z2 && recyclerView.f1544c0 != null) {
            recyclerView.f.K(a0Var);
        }
        a0Var.f720r = null;
        Q qC = c();
        qC.getClass();
        int i2 = a0Var.f;
        ArrayList arrayList = qC.a(i2).f674a;
        if (((P) qC.f677a.get(i2)).b <= arrayList.size()) {
            return;
        }
        a0Var.n();
        arrayList.add(a0Var);
    }

    public final int b(int i2) {
        RecyclerView recyclerView = this.f682h;
        if (i2 >= 0 && i2 < recyclerView.f1544c0.b()) {
            return !recyclerView.f1544c0.g ? i2 : recyclerView.f1545d.e(i2, 0);
        }
        throw new IndexOutOfBoundsException("invalid position " + i2 + ". State item count is " + recyclerView.f1544c0.b() + recyclerView.y());
    }

    public final Q c() {
        if (this.g == null) {
            Q q2 = new Q();
            q2.f677a = new SparseArray();
            q2.b = 0;
            this.g = q2;
        }
        return this.g;
    }

    public final void d() {
        ArrayList arrayList = this.f679c;
        for (int size = arrayList.size() - 1; size >= 0; size--) {
            e(size);
        }
        arrayList.clear();
        int[] iArr = RecyclerView.f1515s0;
        C0048o c0048o = this.f682h.f1542b0;
        int[] iArr2 = c0048o.f824c;
        if (iArr2 != null) {
            Arrays.fill(iArr2, -1);
        }
        c0048o.f825d = 0;
    }

    public final void e(int i2) {
        ArrayList arrayList = this.f679c;
        a((a0) arrayList.get(i2), true);
        arrayList.remove(i2);
    }

    public final void f(View view) {
        a0 a0VarI = RecyclerView.I(view);
        boolean zK = a0VarI.k();
        RecyclerView recyclerView = this.f682h;
        if (zK) {
            recyclerView.removeDetachedView(view, false);
        }
        if (a0VarI.j()) {
            a0VarI.f716n.j(a0VarI);
        } else if (a0VarI.q()) {
            a0VarI.f712j &= -33;
        }
        g(a0VarI);
        if (recyclerView.f1524H == null || a0VarI.h()) {
            return;
        }
        recyclerView.f1524H.d(a0VarI);
    }

    /* JADX WARN: Code duplicated, block: B:16:0x0030  */
    /* JADX WARN: Code duplicated, block: B:39:0x0076  */
    /* JADX WARN: Code duplicated, block: B:41:0x0084  */
    /* JADX WARN: Code duplicated, block: B:43:0x008b  */
    /* JADX WARN: Code duplicated, block: B:46:0x0094 A[LOOP:2: B:42:0x0089->B:46:0x0094, LOOP_END] */
    /* JADX WARN: Code duplicated, block: B:73:0x0097 A[EDGE_INSN: B:73:0x0097->B:47:0x0097 BREAK  A[LOOP:1: B:38:0x0074->B:45:0x0091], SYNTHETIC] */
    /* JADX WARN: Code duplicated, block: B:74:0x0097 A[EDGE_INSN: B:74:0x0097->B:47:0x0097 BREAK  A[LOOP:1: B:38:0x0074->B:45:0x0091, LOOP_LABEL: LOOP:1: B:38:0x0074->B:45:0x0091], SYNTHETIC] */
    public final void g(a0 a0Var) {
        boolean z2;
        boolean z3;
        int i2;
        int i3;
        C0048o c0048o;
        int i4;
        int i5;
        boolean zJ = a0Var.j();
        boolean z4 = false;
        boolean z5 = true;
        RecyclerView recyclerView = this.f682h;
        View view = a0Var.f706a;
        if (zJ || view.getParent() != null) {
            StringBuilder sb = new StringBuilder("Scrapped or attached views may not be recycled. isScrap:");
            sb.append(a0Var.j());
            sb.append(" isAttached:");
            sb.append(view.getParent() != null);
            sb.append(recyclerView.y());
            throw new IllegalArgumentException(sb.toString());
        }
        if (a0Var.k()) {
            throw new IllegalArgumentException("Tmp detached view should be removed from RecyclerView before it can be recycled: " + a0Var + recyclerView.y());
        }
        if (a0Var.p()) {
            throw new IllegalArgumentException("Trying to recycle an ignored view holder. You should first call stopIgnoringView(view) before calling recycle." + recyclerView.y());
        }
        if ((a0Var.f712j & 16) == 0) {
            WeakHashMap weakHashMap = K.J.f401a;
            if (view.hasTransientState()) {
                z2 = true;
            } else {
                z2 = false;
            }
        } else {
            z2 = false;
        }
        D d2 = recyclerView.f1556k;
        if (a0Var.h()) {
            if (this.f <= 0 || a0Var.d(526)) {
                z3 = false;
            } else {
                ArrayList arrayList = this.f679c;
                int size = arrayList.size();
                if (size >= this.f && size > 0) {
                    e(0);
                    size--;
                }
                int[] iArr = RecyclerView.f1515s0;
                if (size > 0) {
                    C0048o c0048o2 = recyclerView.f1542b0;
                    int i6 = a0Var.f707c;
                    if (c0048o2.f824c != null) {
                        int i7 = c0048o2.f825d * 2;
                        int i8 = 0;
                        while (true) {
                            if (i8 >= i7) {
                                i2 = size - 1;
                                loop1: while (i2 >= 0) {
                                    i3 = ((a0) arrayList.get(i2)).f707c;
                                    c0048o = recyclerView.f1542b0;
                                    if (c0048o.f824c != null) {
                                        break;
                                    }
                                    i4 = c0048o.f825d * 2;
                                    i5 = 0;
                                    while (true) {
                                        if (i5 < i4) {
                                            break loop1;
                                        } else if (c0048o.f824c[i5] == i3) {
                                            break;
                                        } else {
                                            i5 += 2;
                                        }
                                    }
                                    i2--;
                                }
                                size = i2 + 1;
                            } else if (c0048o2.f824c[i8] != i6) {
                                i8 += 2;
                            }
                        }
                    } else {
                        i2 = size - 1;
                        loop1: while (i2 >= 0) {
                            i3 = ((a0) arrayList.get(i2)).f707c;
                            c0048o = recyclerView.f1542b0;
                            if (c0048o.f824c != null) {
                                break;
                                break;
                            }
                            i4 = c0048o.f825d * 2;
                            i5 = 0;
                            while (true) {
                                if (i5 < i4) {
                                    break loop1;
                                    break loop1;
                                } else if (c0048o.f824c[i5] == i3) {
                                    break;
                                } else {
                                    i5 += 2;
                                }
                            }
                            i2--;
                        }
                        size = i2 + 1;
                    }
                }
                arrayList.add(size, a0Var);
                z3 = true;
            }
            if (z3) {
                z5 = false;
            } else {
                a(a0Var, true);
            }
            z4 = z3;
        } else {
            z5 = false;
        }
        recyclerView.f.K(a0Var);
        if (z4 || z5 || !z2) {
            return;
        }
        a0Var.f720r = null;
    }

    public final void h(View view) {
        H h2;
        a0 a0VarI = RecyclerView.I(view);
        boolean zD = a0VarI.d(12);
        RecyclerView recyclerView = this.f682h;
        if (!zD && a0VarI.l() && (h2 = recyclerView.f1524H) != null) {
            C0043j c0043j = (C0043j) h2;
            if (a0VarI.c().isEmpty() && c0043j.g && !a0VarI.g()) {
                if (this.b == null) {
                    this.b = new ArrayList();
                }
                a0VarI.f716n = this;
                a0VarI.f717o = true;
                this.b.add(a0VarI);
                return;
            }
        }
        if (a0VarI.g() && !a0VarI.i() && !recyclerView.f1556k.b) {
            throw new IllegalArgumentException("Called scrap view with an invalid view. Invalid views cannot be reused from scrap, they should rebound from recycler pool." + recyclerView.y());
        }
        a0VarI.f716n = this;
        a0VarI.f717o = false;
        this.f678a.add(a0VarI);
    }

    /* JADX WARN: Code duplicated, block: B:110:0x01cd  */
    /* JADX WARN: Code duplicated, block: B:111:0x01cf  */
    /* JADX WARN: Code duplicated, block: B:176:0x030a A[EDGE_INSN: B:176:0x030a->B:177:0x030b BREAK  A[LOOP:6: B:171:0x02f1->B:175:0x0307]] */
    /* JADX WARN: Code duplicated, block: B:213:0x0393 A[PHI: r6 r11
      0x0393: PHI (r6v4 boolean) = (r6v3 boolean), (r6v7 boolean) binds: [B:128:0x022e, B:180:0x0313] A[DONT_GENERATE, DONT_INLINE]
      0x0393: PHI (r11v3 Z.a0) = (r11v2 Z.a0), (r11v6 Z.a0) binds: [B:128:0x022e, B:180:0x0313] A[DONT_GENERATE, DONT_INLINE]] */
    /* JADX WARN: Code duplicated, block: B:240:0x041d  */
    /* JADX WARN: Code duplicated, block: B:242:0x042f  */
    /* JADX WARN: Code duplicated, block: B:248:0x044b  */
    /* JADX WARN: Code duplicated, block: B:251:0x046a  */
    /* JADX WARN: Code duplicated, block: B:254:0x047b  */
    /* JADX WARN: Code duplicated, block: B:258:0x0497  */
    /* JADX WARN: Code duplicated, block: B:264:0x04b0  */
    /* JADX WARN: Code duplicated, block: B:266:0x04b3  */
    /* JADX WARN: Code duplicated, block: B:268:0x04bb  */
    /* JADX WARN: Code duplicated, block: B:269:0x04c0  */
    /* JADX WARN: Code duplicated, block: B:273:0x04c6  */
    /* JADX WARN: Code duplicated, block: B:275:0x04ca  */
    /* JADX WARN: Code duplicated, block: B:278:0x04d1  */
    /* JADX WARN: Code duplicated, block: B:280:0x04d5  */
    /* JADX WARN: Code duplicated, block: B:281:0x04da  */
    /* JADX WARN: Code duplicated, block: B:286:0x04ec  */
    /* JADX WARN: Code duplicated, block: B:289:0x04f1  */
    /* JADX WARN: Code duplicated, block: B:293:0x04fa  */
    /* JADX WARN: Code duplicated, block: B:294:0x0504  */
    /* JADX WARN: Code duplicated, block: B:296:0x050a  */
    /* JADX WARN: Code duplicated, block: B:297:0x0514  */
    /* JADX WARN: Code duplicated, block: B:302:0x051f  */
    /* JADX WARN: Code duplicated, block: B:35:0x007d A[EDGE_INSN: B:35:0x007d->B:36:0x007e BREAK  A[LOOP:0: B:14:0x0027->B:20:0x0041]] */
    /* JADX WARN: Code duplicated, block: B:74:0x011c  */
    public final a0 i(int i2, long j2) {
        boolean z2;
        a0 a0VarD;
        C0010b c0010b;
        int iE;
        int i3;
        D d2;
        ArrayList arrayList;
        ViewGroup.LayoutParams layoutParams;
        long nanoTime;
        long j3;
        AccessibilityManager accessibilityManager;
        boolean z3;
        boolean z4;
        boolean z5;
        c0 c0Var;
        b0 b0Var;
        View.AccessibilityDelegate accessibilityDelegateC;
        long j4;
        ViewGroup.LayoutParams layoutParams2;
        M m2;
        boolean z6;
        a0 a0Var;
        View view;
        int iB;
        D d3;
        boolean z7;
        int size;
        int iE2;
        RecyclerView recyclerView = this.f682h;
        if (i2 < 0 || i2 >= recyclerView.f1544c0.b()) {
            throw new IndexOutOfBoundsException("Invalid item position " + i2 + "(" + i2 + "). Item count:" + recyclerView.f1544c0.b() + recyclerView.y());
        }
        X x2 = recyclerView.f1544c0;
        if (x2.g) {
            ArrayList arrayList2 = this.b;
            if (arrayList2 != null && (size = arrayList2.size()) != 0) {
                int i4 = 0;
                while (true) {
                    if (i4 >= size) {
                        if (recyclerView.f1556k.b && (iE2 = recyclerView.f1545d.e(i2, 0)) > 0 && iE2 < recyclerView.f1556k.a()) {
                            long jB = recyclerView.f1556k.b(iE2);
                            int i5 = 0;
                            while (true) {
                                if (i5 >= size) {
                                    a0VarD = null;
                                    break;
                                }
                                a0 a0Var2 = (a0) this.b.get(i5);
                                if (!a0Var2.q() && a0Var2.f709e == jB) {
                                    a0Var2.a(32);
                                    a0VarD = a0Var2;
                                    break;
                                }
                                i5++;
                            }
                        } else {
                            a0VarD = null;
                            break;
                        }
                    } else {
                        a0VarD = (a0) this.b.get(i4);
                        if (!a0VarD.q() && a0VarD.b() == i2) {
                            a0VarD.a(32);
                            break;
                        }
                        i4++;
                    }
                }
            } else {
                a0VarD = null;
                break;
            }
            z2 = a0VarD != null;
        } else {
            z2 = false;
            a0VarD = null;
        }
        ArrayList arrayList3 = this.f679c;
        ArrayList arrayList4 = this.f678a;
        if (a0VarD == null) {
            int size2 = arrayList4.size();
            int i6 = 0;
            while (true) {
                if (i6 >= size2) {
                    ArrayList arrayList5 = (ArrayList) recyclerView.f1547e.f461d;
                    int size3 = arrayList5.size();
                    int i7 = 0;
                    while (true) {
                        if (i7 >= size3) {
                            view = null;
                            break;
                        }
                        view = (View) arrayList5.get(i7);
                        a0 a0VarI = RecyclerView.I(view);
                        if (a0VarI.b() == i2 && !a0VarI.g() && !a0VarI.i()) {
                            break;
                        }
                        i7++;
                    }
                    if (view == null) {
                        int size4 = arrayList3.size();
                        int i8 = 0;
                        while (true) {
                            if (i8 >= size4) {
                                a0VarD = null;
                                break;
                            }
                            a0 a0Var3 = (a0) arrayList3.get(i8);
                            if (!a0Var3.g() && a0Var3.b() == i2 && !a0Var3.e()) {
                                arrayList3.remove(i8);
                                a0VarD = a0Var3;
                                break;
                            }
                            i8++;
                        }
                    } else {
                        a0 a0VarI2 = RecyclerView.I(view);
                        C0018j c0018j = recyclerView.f1547e;
                        int iIndexOfChild = ((C) c0018j.b).f649a.indexOfChild(view);
                        if (iIndexOfChild < 0) {
                            throw new IllegalArgumentException("view is not a child, cannot hide " + view);
                        }
                        C0036c c0036c = (C0036c) c0018j.f460c;
                        if (!c0036c.d(iIndexOfChild)) {
                            throw new RuntimeException("trying to unhide a view that was not hidden" + view);
                        }
                        c0036c.a(iIndexOfChild);
                        c0018j.u(view);
                        C0018j c0018j2 = recyclerView.f1547e;
                        int iIndexOfChild2 = ((C) c0018j2.b).f649a.indexOfChild(view);
                        if (iIndexOfChild2 == -1) {
                            iB = -1;
                        } else {
                            C0036c c0036c2 = (C0036c) c0018j2.f460c;
                            if (c0036c2.d(iIndexOfChild2)) {
                                iB = -1;
                            } else {
                                iB = iIndexOfChild2 - c0036c2.b(iIndexOfChild2);
                            }
                        }
                        if (iB == -1) {
                            throw new IllegalStateException("layout index should not be -1 after unhiding a view:" + a0VarI2 + recyclerView.y());
                        }
                        recyclerView.f1547e.d(iB);
                        h(view);
                        a0VarI2.a(8224);
                        a0VarD = a0VarI2;
                        break;
                    }
                } else {
                    a0 a0Var4 = (a0) arrayList4.get(i6);
                    if (!a0Var4.q() && a0Var4.b() == i2 && !a0Var4.g() && (x2.g || !a0Var4.i())) {
                        a0Var4.a(32);
                        a0VarD = a0Var4;
                        break;
                    }
                    i6++;
                }
            }
            if (a0VarD != null) {
                if (a0VarD.i()) {
                    z7 = x2.g;
                } else {
                    int i9 = a0VarD.f707c;
                    if (i9 < 0 || i9 >= recyclerView.f1556k.a()) {
                        throw new IndexOutOfBoundsException("Inconsistency detected. Invalid view holder adapter position" + a0VarD + recyclerView.y());
                    }
                    if (x2.g) {
                        d3 = recyclerView.f1556k;
                        if (d3.b) {
                        }
                        z7 = true;
                    } else {
                        recyclerView.f1556k.getClass();
                        if (a0VarD.f != 0) {
                            z7 = false;
                        } else {
                            d3 = recyclerView.f1556k;
                            if (d3.b || a0VarD.f709e == d3.b(a0VarD.f707c)) {
                                z7 = true;
                            } else {
                                z7 = false;
                            }
                        }
                    }
                }
                if (z7) {
                    z2 = true;
                } else {
                    a0VarD.a(4);
                    if (a0VarD.j()) {
                        recyclerView.removeDetachedView(a0VarD.f706a, false);
                        a0VarD.f716n.j(a0VarD);
                    } else if (a0VarD.q()) {
                        a0VarD.f712j &= -33;
                    }
                    g(a0VarD);
                    a0VarD = null;
                }
            }
        }
        if (a0VarD != null) {
            c0010b = null;
        } else {
            int iE3 = recyclerView.f1545d.e(i2, 0);
            if (iE3 < 0 || iE3 >= recyclerView.f1556k.a()) {
                throw new IndexOutOfBoundsException("Inconsistency detected. Invalid item position " + i2 + "(offset:" + iE3 + ").state:" + x2.b() + recyclerView.y());
            }
            recyclerView.f1556k.getClass();
            D d4 = recyclerView.f1556k;
            if (d4.b) {
                long jB2 = d4.b(iE3);
                int size5 = arrayList4.size() - 1;
                while (true) {
                    if (size5 < 0) {
                        int size6 = arrayList3.size() - 1;
                        while (true) {
                            if (size6 >= 0) {
                                a0 a0Var5 = (a0) arrayList3.get(size6);
                                if (a0Var5.f709e != jB2 || a0Var5.e()) {
                                    size6--;
                                } else {
                                    if (a0Var5.f == 0) {
                                        arrayList3.remove(size6);
                                        a0VarD = a0Var5;
                                        break;
                                    }
                                    e(size6);
                                }
                            }
                            a0VarD = null;
                            break;
                        }
                    }
                    a0 a0Var6 = (a0) arrayList4.get(size5);
                    if (a0Var6.f709e == jB2 && !a0Var6.q()) {
                        if (a0Var6.f == 0) {
                            a0Var6.a(32);
                            if (a0Var6.i() && !x2.g) {
                                a0Var6.f712j = (a0Var6.f712j & (-15)) | 2;
                            }
                            a0VarD = a0Var6;
                            break;
                        }
                        arrayList4.remove(size5);
                        View view2 = a0Var6.f706a;
                        recyclerView.removeDetachedView(view2, false);
                        a0 a0VarI3 = RecyclerView.I(view2);
                        a0VarI3.f716n = null;
                        a0VarI3.f717o = false;
                        a0VarI3.f712j &= -33;
                        g(a0VarI3);
                    }
                    size5--;
                }
                if (a0VarD != null) {
                    a0VarD.f707c = iE3;
                    z2 = true;
                }
            }
            if (a0VarD == null) {
                P p2 = (P) c().f677a.get(0);
                if (p2 == null) {
                    a0Var = null;
                    break;
                }
                ArrayList arrayList6 = p2.f674a;
                if (!arrayList6.isEmpty()) {
                    int size7 = arrayList6.size() - 1;
                    while (true) {
                        if (size7 < 0) {
                            a0Var = null;
                            break;
                        }
                        if (!((a0) arrayList6.get(size7)).e()) {
                            a0Var = (a0) arrayList6.remove(size7);
                            break;
                        }
                        size7--;
                    }
                } else {
                    a0Var = null;
                    break;
                }
                if (a0Var != null) {
                    a0Var.n();
                    int[] iArr = RecyclerView.f1515s0;
                }
                a0VarD = a0Var;
            }
            if (a0VarD == null) {
                long nanoTime2 = recyclerView.getNanoTime();
                if (j2 != Long.MAX_VALUE) {
                    long j5 = this.g.a(0).f675c;
                    if (!(j5 == 0 || j5 + nanoTime2 < j2)) {
                        return null;
                    }
                }
                c0010b = null;
                D d5 = recyclerView.f1556k;
                d5.getClass();
                try {
                    int i10 = G.h.f175a;
                    Trace.beginSection("RV CreateView");
                    a0VarD = d5.d(recyclerView);
                    View view3 = a0VarD.f706a;
                    if (view3.getParent() != null) {
                        throw new IllegalStateException("ViewHolder views must not be attached when created. Ensure that you are not passing 'true' to the attachToRoot parameter of LayoutInflater.inflate(..., boolean attachToRoot)");
                    }
                    a0VarD.f = 0;
                    Trace.endSection();
                    int[] iArr2 = RecyclerView.f1515s0;
                    RecyclerView recyclerViewD = RecyclerView.D(view3);
                    if (recyclerViewD != null) {
                        a0VarD.b = new WeakReference(recyclerViewD);
                    }
                    long nanoTime3 = recyclerView.getNanoTime() - nanoTime2;
                    P pA = this.g.a(0);
                    long j6 = pA.f675c;
                    if (j6 != 0) {
                        nanoTime3 = (nanoTime3 / 4) + ((j6 / 4) * 3);
                    }
                    pA.f675c = nanoTime3;
                } catch (Throwable th) {
                    int i11 = G.h.f175a;
                    Trace.endSection();
                    throw th;
                }
            } else {
                c0010b = null;
            }
        }
        if (z2 && !x2.g && a0VarD.d(8192)) {
            a0VarD.f712j &= -8193;
            if (x2.f694j) {
                H.b(a0VarD);
                H h2 = recyclerView.f1524H;
                a0VarD.c();
                h2.getClass();
                C0022n c0022n = new C0022n();
                c0022n.a(a0VarD);
                recyclerView.T(a0VarD, c0022n);
            }
        }
        boolean z8 = x2.g;
        View view4 = a0VarD.f706a;
        if (!z8 || !a0VarD.f()) {
            if (a0VarD.f()) {
                if (((a0VarD.f712j & 2) != 0) || a0VarD.g()) {
                    iE = recyclerView.f1545d.e(i2, 0);
                    a0VarD.f720r = recyclerView;
                    i3 = a0VarD.f;
                    long nanoTime4 = recyclerView.getNanoTime();
                    if (j2 != Long.MAX_VALUE) {
                        j4 = this.g.a(i3).f676d;
                        if (j4 != 0) {
                        }
                    }
                    d2 = recyclerView.f1556k;
                    d2.getClass();
                    a0VarD.f707c = iE;
                    if (d2.b) {
                        a0VarD.f709e = d2.b(iE);
                    }
                    a0VarD.f712j = (a0VarD.f712j & (-520)) | 1;
                    int i12 = G.h.f175a;
                    Trace.beginSection("RV OnBindView");
                    a0VarD.c();
                    d2.c(a0VarD, iE);
                    arrayList = a0VarD.f713k;
                    if (arrayList != null) {
                        arrayList.clear();
                    }
                    a0VarD.f712j &= -1025;
                    layoutParams = view4.getLayoutParams();
                    if (layoutParams instanceof M) {
                        ((M) layoutParams).f672c = true;
                    }
                    Trace.endSection();
                    nanoTime = recyclerView.getNanoTime() - nanoTime4;
                    P pA2 = this.g.a(a0VarD.f);
                    j3 = pA2.f676d;
                    if (j3 != 0) {
                        nanoTime = (nanoTime / 4) + ((j3 / 4) * 3);
                    }
                    pA2.f676d = nanoTime;
                    accessibilityManager = recyclerView.f1577x;
                    if (accessibilityManager == null) {
                        z3 = false;
                    } else {
                        z3 = false;
                    }
                    if (z3) {
                        WeakHashMap weakHashMap = K.J.f401a;
                        if (view4.getImportantForAccessibility() == 0) {
                            z4 = true;
                            view4.setImportantForAccessibility(1);
                        } else {
                            z4 = true;
                        }
                        c0Var = recyclerView.f1555j0;
                        if (c0Var != null) {
                            b0Var = c0Var.f729e;
                            if (b0Var != null) {
                                accessibilityDelegateC = K.J.c(view4);
                                if (accessibilityDelegateC != null) {
                                    if (accessibilityDelegateC instanceof C0009a) {
                                        c0010b = ((C0009a) accessibilityDelegateC).f428a;
                                    } else {
                                        c0010b = new C0010b(accessibilityDelegateC);
                                    }
                                }
                                if (c0010b != null) {
                                    b0Var.f726e.put(view4, c0010b);
                                }
                            }
                            K.J.l(view4, b0Var);
                        }
                    } else {
                        z4 = true;
                    }
                    if (x2.g) {
                        a0VarD.g = i2;
                    }
                    z5 = z4;
                }
            } else {
                iE = recyclerView.f1545d.e(i2, 0);
                a0VarD.f720r = recyclerView;
                i3 = a0VarD.f;
                long nanoTime5 = recyclerView.getNanoTime();
                if (j2 != Long.MAX_VALUE) {
                    j4 = this.g.a(i3).f676d;
                    if (j4 != 0 || j4 + nanoTime5 < j2) {
                    }
                }
                d2 = recyclerView.f1556k;
                d2.getClass();
                a0VarD.f707c = iE;
                if (d2.b) {
                    a0VarD.f709e = d2.b(iE);
                }
                a0VarD.f712j = (a0VarD.f712j & (-520)) | 1;
                int i13 = G.h.f175a;
                Trace.beginSection("RV OnBindView");
                a0VarD.c();
                d2.c(a0VarD, iE);
                arrayList = a0VarD.f713k;
                if (arrayList != null) {
                    arrayList.clear();
                }
                a0VarD.f712j &= -1025;
                layoutParams = view4.getLayoutParams();
                if (layoutParams instanceof M) {
                    ((M) layoutParams).f672c = true;
                }
                Trace.endSection();
                nanoTime = recyclerView.getNanoTime() - nanoTime5;
                P pA3 = this.g.a(a0VarD.f);
                j3 = pA3.f676d;
                if (j3 != 0) {
                    nanoTime = (nanoTime / 4) + ((j3 / 4) * 3);
                }
                pA3.f676d = nanoTime;
                accessibilityManager = recyclerView.f1577x;
                if (accessibilityManager == null && accessibilityManager.isEnabled()) {
                    z3 = true;
                } else {
                    z3 = false;
                }
                if (z3) {
                    WeakHashMap weakHashMap2 = K.J.f401a;
                    if (view4.getImportantForAccessibility() == 0) {
                        z4 = true;
                        view4.setImportantForAccessibility(1);
                    } else {
                        z4 = true;
                    }
                    c0Var = recyclerView.f1555j0;
                    if (c0Var != null) {
                        b0Var = c0Var.f729e;
                        if (b0Var != null) {
                            accessibilityDelegateC = K.J.c(view4);
                            if (accessibilityDelegateC != null) {
                                if (accessibilityDelegateC instanceof C0009a) {
                                    c0010b = ((C0009a) accessibilityDelegateC).f428a;
                                } else {
                                    c0010b = new C0010b(accessibilityDelegateC);
                                }
                            }
                            if (c0010b != null && c0010b != b0Var) {
                                b0Var.f726e.put(view4, c0010b);
                            }
                        }
                        K.J.l(view4, b0Var);
                    }
                } else {
                    z4 = true;
                }
                if (x2.g) {
                    a0VarD.g = i2;
                }
                z5 = z4;
            }
            layoutParams2 = view4.getLayoutParams();
            if (layoutParams2 == null) {
                m2 = (M) recyclerView.generateDefaultLayoutParams();
                view4.setLayoutParams(m2);
            } else if (recyclerView.checkLayoutParams(layoutParams2)) {
                m2 = (M) layoutParams2;
            } else {
                m2 = (M) recyclerView.generateLayoutParams(layoutParams2);
                view4.setLayoutParams(m2);
            }
            m2.f671a = a0VarD;
            if (z2 || !z5) {
                z6 = false;
            } else {
                z6 = z4;
            }
            m2.f673d = z6;
            return a0VarD;
        }
        a0VarD.g = i2;
        z5 = false;
        z4 = true;
        layoutParams2 = view4.getLayoutParams();
        if (layoutParams2 == null) {
            m2 = (M) recyclerView.generateDefaultLayoutParams();
            view4.setLayoutParams(m2);
        } else if (recyclerView.checkLayoutParams(layoutParams2)) {
            m2 = (M) recyclerView.generateLayoutParams(layoutParams2);
            view4.setLayoutParams(m2);
        } else {
            m2 = (M) layoutParams2;
        }
        m2.f671a = a0VarD;
        if (z2) {
            z6 = false;
        } else {
            z6 = false;
        }
        m2.f673d = z6;
        return a0VarD;
    }

    public final void j(a0 a0Var) {
        if (a0Var.f717o) {
            this.b.remove(a0Var);
        } else {
            this.f678a.remove(a0Var);
        }
        a0Var.f716n = null;
        a0Var.f717o = false;
        a0Var.f712j &= -33;
    }

    public final void k() {
        L l2 = this.f682h.f1558l;
        this.f = this.f681e + (l2 != null ? l2.f665j : 0);
        ArrayList arrayList = this.f679c;
        for (int size = arrayList.size() - 1; size >= 0 && arrayList.size() > this.f; size--) {
            e(size);
        }
    }
}
