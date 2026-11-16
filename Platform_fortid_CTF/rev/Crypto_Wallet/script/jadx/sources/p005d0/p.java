package p005d0;

import H0.n;
import android.animation.Animator;
import android.util.SparseArray;
import android.view.View;
import android.view.ViewTreeObserver;
import android.view.WindowId;
import android.widget.FrameLayout;
import java.util.ArrayList;
import java.util.Iterator;
import p023o.f;
import p023o.h;

/* JADX INFO: loaded from: classes.dex */
public final class p implements ViewTreeObserver.OnPreDrawListener, View.OnAttachStateChangeListener {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public m f2066a;
    public FrameLayout b;

    /* JADX WARN: Code duplicated, block: B:101:0x0214  */
    /* JADX WARN: Code duplicated, block: B:102:0x0220  */
    /* JADX WARN: Code duplicated, block: B:106:0x0232  */
    /* JADX WARN: Code duplicated, block: B:133:0x01e0 A[EDGE_INSN: B:133:0x01e0->B:89:0x01e0 BREAK  A[LOOP:1: B:19:0x0087->B:88:0x01d7], SYNTHETIC] */
    /* JADX WARN: Code duplicated, block: B:14:0x004e  */
    /* JADX WARN: Code duplicated, block: B:166:0x01fe A[SYNTHETIC] */
    /* JADX WARN: Code duplicated, block: B:17:0x0058 A[LOOP:0: B:15:0x0052->B:17:0x0058, LOOP_END] */
    /* JADX WARN: Code duplicated, block: B:21:0x008c  */
    /* JADX WARN: Code duplicated, block: B:23:0x0090  */
    /* JADX WARN: Code duplicated, block: B:25:0x0093  */
    /* JADX WARN: Code duplicated, block: B:27:0x0096  */
    /* JADX WARN: Code duplicated, block: B:30:0x009c  */
    /* JADX WARN: Code duplicated, block: B:32:0x00a7  */
    /* JADX WARN: Code duplicated, block: B:44:0x00ee  */
    /* JADX WARN: Code duplicated, block: B:46:0x00f6  */
    /* JADX WARN: Code duplicated, block: B:48:0x0106  */
    /* JADX WARN: Code duplicated, block: B:61:0x014e  */
    /* JADX WARN: Code duplicated, block: B:63:0x0158  */
    /* JADX WARN: Code duplicated, block: B:76:0x019f  */
    /* JADX WARN: Code duplicated, block: B:78:0x01a6  */
    /* JADX WARN: Code duplicated, block: B:92:0x01e5  */
    /* JADX WARN: Code duplicated, block: B:94:0x01f3  */
    /* JADX WARN: Code duplicated, block: B:99:0x0206  */
    @Override // android.view.ViewTreeObserver.OnPreDrawListener
    public final boolean onPreDraw() {
        ArrayList arrayList;
        m mVar;
        int i2;
        n nVar;
        n nVar2;
        f fVar;
        f fVar2;
        int i3;
        int[] iArr;
        int i4;
        int i5;
        f fVarP;
        int i6;
        Animator animator;
        j jVar;
        View view;
        u uVar;
        u uVar2;
        int i7;
        n nVar3;
        int i8;
        View view2;
        u uVar3;
        f fVar3;
        int i9;
        int i10;
        View view3;
        SparseArray sparseArray;
        int size;
        int i11;
        View view4;
        View view5;
        h hVar;
        int iE;
        int i12;
        View view6;
        n nVar4;
        Iterator it;
        FrameLayout frameLayout = this.b;
        frameLayout.getViewTreeObserver().removeOnPreDrawListener(this);
        frameLayout.removeOnAttachStateChangeListener(this);
        ArrayList arrayList2 = q.f2068c;
        FrameLayout frameLayout2 = this.b;
        int i13 = 1;
        if (!arrayList2.remove(frameLayout2)) {
            return true;
        }
        f fVarB = q.b();
        ArrayList arrayList3 = (ArrayList) fVarB.get(frameLayout2);
        if (arrayList3 != null) {
            arrayList = arrayList3.size() > 0 ? new ArrayList(arrayList3) : null;
            mVar = this.f2066a;
            arrayList3.add(mVar);
            mVar.a(new o(this, fVarB));
            i2 = 0;
            mVar.h(frameLayout2, false);
            if (arrayList != null) {
                it = arrayList.iterator();
                while (it.hasNext()) {
                    ((m) it.next()).y(frameLayout2);
                }
            }
            mVar.f2053k = new ArrayList();
            mVar.f2054l = new ArrayList();
            nVar = mVar.g;
            nVar2 = mVar.f2050h;
            fVar = new f((f) nVar.f260a);
            fVar2 = new f((f) nVar2.f260a);
            i3 = 0;
            while (true) {
                iArr = mVar.f2052j;
                if (i3 < iArr.length) {
                    break;
                }
                i7 = iArr[i3];
                if (i7 != i13) {
                    nVar3 = nVar;
                    for (i8 = fVar.f2918i - 1; i8 >= 0; i8--) {
                        view2 = (View) fVar.f(i8);
                        if (view2 == null && mVar.t(view2) && (uVar3 = (u) fVar2.remove(view2)) != null && mVar.t(uVar3.b)) {
                            mVar.f2053k.add((u) fVar.g(i8));
                            mVar.f2054l.add(uVar3);
                        }
                    }
                } else if (i7 != 2) {
                    nVar3 = nVar;
                    fVar3 = (f) nVar3.f262d;
                    i9 = fVar3.f2918i;
                    for (i10 = 0; i10 < i9; i10++) {
                        view3 = (View) fVar3.i(i10);
                        if (view3 == null && mVar.t(view3)) {
                            View view7 = (View) ((f) nVar2.f262d).get(fVar3.f(i10));
                            if (view7 != null && mVar.t(view7)) {
                                u uVar4 = (u) fVar.get(view3);
                                u uVar5 = (u) fVar2.get(view7);
                                if (uVar4 != null && uVar5 != null) {
                                    mVar.f2053k.add(uVar4);
                                    mVar.f2054l.add(uVar5);
                                    fVar.remove(view3);
                                    fVar2.remove(view7);
                                }
                            }
                        }
                    }
                } else if (i7 != 3) {
                    if (i7 == 4) {
                        hVar = (h) nVar.f261c;
                        iE = hVar.e();
                        i12 = i2;
                        while (i12 < iE) {
                            view6 = (View) hVar.f(i12);
                            if (view6 == null && mVar.t(view6)) {
                                nVar4 = nVar;
                                View view8 = (View) ((h) nVar2.f261c).b(hVar.c(i12));
                                if (view8 != null && mVar.t(view8)) {
                                    u uVar6 = (u) fVar.get(view6);
                                    u uVar7 = (u) fVar2.get(view8);
                                    if (uVar6 != null && uVar7 != null) {
                                        mVar.f2053k.add(uVar6);
                                        mVar.f2054l.add(uVar7);
                                        fVar.remove(view6);
                                        fVar2.remove(view8);
                                    }
                                }
                            } else {
                                nVar4 = nVar;
                            }
                            i12++;
                            nVar = nVar4;
                        }
                    }
                    nVar3 = nVar;
                } else {
                    nVar3 = nVar;
                    sparseArray = (SparseArray) nVar3.b;
                    SparseArray sparseArray2 = (SparseArray) nVar2.b;
                    size = sparseArray.size();
                    for (i11 = 0; i11 < size; i11++) {
                        view4 = (View) sparseArray.valueAt(i11);
                        if (view4 == null && mVar.t(view4) && (view5 = (View) sparseArray2.get(sparseArray.keyAt(i11))) != null && mVar.t(view5)) {
                            u uVar8 = (u) fVar.get(view4);
                            u uVar9 = (u) fVar2.get(view5);
                            if (uVar8 != null && uVar9 != null) {
                                mVar.f2053k.add(uVar8);
                                mVar.f2054l.add(uVar9);
                                fVar.remove(view4);
                                fVar2.remove(view5);
                            }
                        }
                    }
                }
                i3++;
                nVar = nVar3;
                i2 = 0;
                i13 = 1;
            }
            for (i4 = 0; i4 < fVar.f2918i; i4++) {
                uVar2 = (u) fVar.i(i4);
                if (mVar.t(uVar2.b)) {
                    mVar.f2053k.add(uVar2);
                    mVar.f2054l.add(null);
                }
            }
            for (i5 = 0; i5 < fVar2.f2918i; i5++) {
                uVar = (u) fVar2.i(i5);
                if (mVar.t(uVar.b)) {
                    mVar.f2054l.add(uVar);
                    mVar.f2053k.add(null);
                }
            }
            fVarP = m.p();
            int i14 = fVarP.f2918i;
            WindowId windowId = frameLayout2.getWindowId();
            for (i6 = i14 - 1; i6 >= 0; i6--) {
                animator = (Animator) fVarP.f(i6);
                if (animator == null && (jVar = (j) fVarP.get(animator)) != null && (view = jVar.f2034a) != null && windowId.equals(jVar.f2036d)) {
                    u uVarR = mVar.r(view, true);
                    u uVarN = mVar.n(view, true);
                    if (uVarR == null && uVarN == null) {
                        uVarN = (u) ((f) mVar.f2050h.f260a).get(view);
                    }
                    if (uVarR != null || uVarN != null) {
                        u uVar10 = jVar.f2035c;
                        m mVar2 = jVar.f2037e;
                        if (mVar2.s(uVar10, uVarN)) {
                            mVar2.o().getClass();
                            if (animator.isRunning() || animator.isStarted()) {
                                animator.cancel();
                            } else {
                                fVarP.remove(animator);
                            }
                        }
                    }
                }
            }
            mVar.l(frameLayout2, mVar.g, mVar.f2050h, mVar.f2053k, mVar.f2054l);
            mVar.z();
            return true;
        }
        arrayList3 = new ArrayList();
        fVarB.put(frameLayout2, arrayList3);
        mVar = this.f2066a;
        arrayList3.add(mVar);
        mVar.a(new o(this, fVarB));
        i2 = 0;
        mVar.h(frameLayout2, false);
        if (arrayList != null) {
            it = arrayList.iterator();
            while (it.hasNext()) {
                ((m) it.next()).y(frameLayout2);
            }
        }
        mVar.f2053k = new ArrayList();
        mVar.f2054l = new ArrayList();
        nVar = mVar.g;
        nVar2 = mVar.f2050h;
        fVar = new f((f) nVar.f260a);
        fVar2 = new f((f) nVar2.f260a);
        i3 = 0;
        while (true) {
            iArr = mVar.f2052j;
            if (i3 < iArr.length) {
                break;
                break;
            }
            i7 = iArr[i3];
            if (i7 != i13) {
                nVar3 = nVar;
                while (i8 >= 0) {
                    view2 = (View) fVar.f(i8);
                    if (view2 == null) {
                    }
                }
            } else if (i7 != 2) {
                nVar3 = nVar;
                fVar3 = (f) nVar3.f262d;
                i9 = fVar3.f2918i;
                while (i10 < i9) {
                    view3 = (View) fVar3.i(i10);
                    if (view3 == null) {
                    }
                }
            } else if (i7 != 3) {
                if (i7 == 4) {
                    hVar = (h) nVar.f261c;
                    iE = hVar.e();
                    i12 = i2;
                    while (i12 < iE) {
                        view6 = (View) hVar.f(i12);
                        if (view6 == null) {
                            nVar4 = nVar;
                        } else {
                            nVar4 = nVar;
                        }
                        i12++;
                        nVar = nVar4;
                    }
                }
                nVar3 = nVar;
            } else {
                nVar3 = nVar;
                sparseArray = (SparseArray) nVar3.b;
                SparseArray sparseArray3 = (SparseArray) nVar2.b;
                size = sparseArray.size();
                while (i11 < size) {
                    view4 = (View) sparseArray.valueAt(i11);
                    if (view4 == null) {
                    }
                }
            }
            i3++;
            nVar = nVar3;
            i2 = 0;
            i13 = 1;
        }
        while (i4 < fVar.f2918i) {
            uVar2 = (u) fVar.i(i4);
            if (mVar.t(uVar2.b)) {
                mVar.f2053k.add(uVar2);
                mVar.f2054l.add(null);
            }
        }
        while (i5 < fVar2.f2918i) {
            uVar = (u) fVar2.i(i5);
            if (mVar.t(uVar.b)) {
                mVar.f2054l.add(uVar);
                mVar.f2053k.add(null);
            }
        }
        fVarP = m.p();
        int i15 = fVarP.f2918i;
        WindowId windowId2 = frameLayout2.getWindowId();
        while (i6 >= 0) {
            animator = (Animator) fVarP.f(i6);
            if (animator == null) {
            }
        }
        mVar.l(frameLayout2, mVar.g, mVar.f2050h, mVar.f2053k, mVar.f2054l);
        mVar.z();
        return true;
    }

    @Override // android.view.View.OnAttachStateChangeListener
    public final void onViewAttachedToWindow(View view) {
    }

    @Override // android.view.View.OnAttachStateChangeListener
    public final void onViewDetachedFromWindow(View view) {
        FrameLayout frameLayout = this.b;
        frameLayout.getViewTreeObserver().removeOnPreDrawListener(this);
        frameLayout.removeOnAttachStateChangeListener(this);
        ArrayList arrayList = q.f2068c;
        FrameLayout frameLayout2 = this.b;
        arrayList.remove(frameLayout2);
        ArrayList arrayList2 = (ArrayList) q.b().get(frameLayout2);
        if (arrayList2 != null && arrayList2.size() > 0) {
            Iterator it = arrayList2.iterator();
            while (it.hasNext()) {
                ((m) it.next()).y(frameLayout2);
            }
        }
        this.f2066a.i(true);
    }
}
