package I0;

import K.J;
import Z.C0038e;
import Z.C0041h;
import Z.C0042i;
import Z.C0043j;
import Z.C0046m;
import Z.RunnableC0037d;
import Z.a0;
import android.animation.ValueAnimator;
import android.os.SystemClock;
import android.text.TextUtils;
import android.view.MotionEvent;
import android.view.View;
import android.view.ViewPropertyAnimator;
import android.view.animation.AnimationUtils;
import android.view.inputmethod.InputMethodManager;
import android.widget.ListView;
import androidx.appcompat.widget.ActionMenuView;
import androidx.appcompat.widget.SearchView$SearchAutoComplete;
import androidx.appcompat.widget.Toolbar;
import androidx.fragment.app.AnimationAnimationListenerC0063e;
import androidx.fragment.app.DialogInterfaceOnCancelListenerC0071m;
import androidx.recyclerview.widget.RecyclerView;
import androidx.recyclerview.widget.StaggeredGridLayoutManager;
import com.google.android.material.bottomsheet.BottomSheetBehavior;
import com.google.android.material.internal.CheckableImageButton;
import com.google.android.material.textfield.TextInputLayout;
import java.util.ArrayList;
import java.util.Iterator;
import java.util.WeakHashMap;
import p013j.C0132k;
import p013j.C0148s0;

/* JADX INFO: loaded from: classes.dex */
public final class E implements Runnable {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final /* synthetic */ int f289a;
    public final /* synthetic */ Object b;

    public /* synthetic */ E(int i2, Object obj) {
        this.f289a = i2;
        this.b = obj;
    }

    @Override // java.lang.Runnable
    public final void run() {
        int i2;
        boolean z2;
        C0132k c0132k;
        Object obj = this.b;
        switch (this.f289a) {
            case 0:
                CheckableImageButton checkableImageButton = ((TextInputLayout) obj).f1896c.g;
                checkableImageButton.performClick();
                checkableImageButton.jumpDrawablesToCurrentState();
                return;
            case 1:
                N.d dVar = (N.d) obj;
                if (dVar.f527o) {
                    boolean z3 = dVar.f525m;
                    N.a aVar = dVar.f516a;
                    if (z3) {
                        dVar.f525m = false;
                        long jCurrentAnimationTimeMillis = AnimationUtils.currentAnimationTimeMillis();
                        aVar.f512e = jCurrentAnimationTimeMillis;
                        aVar.g = -1L;
                        aVar.f = jCurrentAnimationTimeMillis;
                        aVar.f513h = 0.5f;
                    }
                    if ((aVar.g > 0 && AnimationUtils.currentAnimationTimeMillis() > aVar.g + ((long) aVar.f514i)) || !dVar.e()) {
                        dVar.f527o = false;
                        return;
                    }
                    boolean z4 = dVar.f526n;
                    ListView listView = dVar.f517c;
                    if (z4) {
                        dVar.f526n = false;
                        long jUptimeMillis = SystemClock.uptimeMillis();
                        MotionEvent motionEventObtain = MotionEvent.obtain(jUptimeMillis, jUptimeMillis, 3, 0.0f, 0.0f, 0);
                        listView.onTouchEvent(motionEventObtain);
                        motionEventObtain.recycle();
                    }
                    if (aVar.f == 0) {
                        throw new RuntimeException("Cannot compute scroll delta before calling start()");
                    }
                    long jCurrentAnimationTimeMillis2 = AnimationUtils.currentAnimationTimeMillis();
                    float fA = aVar.a(jCurrentAnimationTimeMillis2);
                    long j2 = jCurrentAnimationTimeMillis2 - aVar.f;
                    aVar.f = jCurrentAnimationTimeMillis2;
                    dVar.f529q.scrollListBy((int) (j2 * ((fA * 4.0f) + ((-4.0f) * fA * fA)) * aVar.f511d));
                    WeakHashMap weakHashMap = J.f401a;
                    listView.postOnAnimation(this);
                    return;
                }
                return;
            case 2:
                ((P.f) obj).n(0);
                return;
            case 3:
                C0046m c0046m = (C0046m) obj;
                int i3 = c0046m.f797A;
                ValueAnimator valueAnimator = c0046m.f821z;
                if (i3 != 1) {
                    i2 = 2;
                    if (i3 != 2) {
                        return;
                    }
                } else {
                    i2 = 2;
                    valueAnimator.cancel();
                }
                c0046m.f797A = 3;
                float[] fArr = new float[i2];
                fArr[0] = ((Float) valueAnimator.getAnimatedValue()).floatValue();
                fArr[1] = 0.0f;
                valueAnimator.setFloatValues(fArr);
                valueAnimator.setDuration(500);
                valueAnimator.start();
                return;
            case 4:
                RecyclerView recyclerView = (RecyclerView) obj;
                Z.H h2 = recyclerView.f1524H;
                if (h2 != null) {
                    C0043j c0043j = (C0043j) h2;
                    ArrayList arrayList = c0043j.f775h;
                    boolean zIsEmpty = arrayList.isEmpty();
                    ArrayList arrayList2 = c0043j.f777j;
                    boolean zIsEmpty2 = arrayList2.isEmpty();
                    ArrayList arrayList3 = c0043j.f778k;
                    boolean zIsEmpty3 = arrayList3.isEmpty();
                    ArrayList arrayList4 = c0043j.f776i;
                    boolean zIsEmpty4 = arrayList4.isEmpty();
                    if (!zIsEmpty || !zIsEmpty2 || !zIsEmpty4 || !zIsEmpty3) {
                        Iterator it = arrayList.iterator();
                        while (true) {
                            boolean zHasNext = it.hasNext();
                            long j3 = c0043j.f653d;
                            if (zHasNext) {
                                a0 a0Var = (a0) it.next();
                                View view = a0Var.f706a;
                                ViewPropertyAnimator viewPropertyAnimatorAnimate = view.animate();
                                c0043j.f784q.add(a0Var);
                                viewPropertyAnimatorAnimate.setDuration(j3).alpha(0.0f).setListener(new C0038e(c0043j, a0Var, viewPropertyAnimatorAnimate, view)).start();
                            } else {
                                arrayList.clear();
                                if (!zIsEmpty2) {
                                    ArrayList arrayList5 = new ArrayList();
                                    arrayList5.addAll(arrayList2);
                                    c0043j.f780m.add(arrayList5);
                                    arrayList2.clear();
                                    RunnableC0037d runnableC0037d = new RunnableC0037d(c0043j, arrayList5, 0);
                                    if (zIsEmpty) {
                                        runnableC0037d.run();
                                    } else {
                                        View view2 = ((C0042i) arrayList5.get(0)).f766a.f706a;
                                        WeakHashMap weakHashMap2 = J.f401a;
                                        view2.postOnAnimationDelayed(runnableC0037d, j3);
                                    }
                                }
                                if (!zIsEmpty3) {
                                    ArrayList arrayList6 = new ArrayList();
                                    arrayList6.addAll(arrayList3);
                                    c0043j.f781n.add(arrayList6);
                                    arrayList3.clear();
                                    RunnableC0037d runnableC0037d2 = new RunnableC0037d(c0043j, arrayList6, 1);
                                    if (zIsEmpty) {
                                        runnableC0037d2.run();
                                    } else {
                                        View view3 = ((C0041h) arrayList6.get(0)).f753a.f706a;
                                        WeakHashMap weakHashMap3 = J.f401a;
                                        view3.postOnAnimationDelayed(runnableC0037d2, j3);
                                    }
                                }
                                if (!zIsEmpty4) {
                                    ArrayList arrayList7 = new ArrayList();
                                    arrayList7.addAll(arrayList4);
                                    c0043j.f779l.add(arrayList7);
                                    arrayList4.clear();
                                    RunnableC0037d runnableC0037d3 = new RunnableC0037d(c0043j, arrayList7, 2);
                                    if (zIsEmpty && zIsEmpty2 && zIsEmpty3) {
                                        runnableC0037d3.run();
                                    } else {
                                        if (zIsEmpty) {
                                            j3 = 0;
                                        }
                                        long jMax = Math.max(!zIsEmpty2 ? c0043j.f654e : 0L, !zIsEmpty3 ? c0043j.f : 0L) + j3;
                                        View view4 = ((a0) arrayList7.get(0)).f706a;
                                        WeakHashMap weakHashMap4 = J.f401a;
                                        view4.postOnAnimationDelayed(runnableC0037d3, jMax);
                                    }
                                }
                            }
                        }
                    }
                    z2 = false;
                } else {
                    z2 = false;
                }
                recyclerView.f1553i0 = z2;
                return;
            case 5:
                ((StaggeredGridLayoutManager) obj).B0();
                return;
            case 6:
                try {
                    super/*android.app.Activity*/.onBackPressed();
                    return;
                } catch (IllegalStateException e2) {
                    if (!TextUtils.equals(e2.getMessage(), "Can not perform this action after onSaveInstanceState")) {
                        throw e2;
                    }
                    return;
                } catch (NullPointerException e3) {
                    if (!TextUtils.equals(e3.getMessage(), "Attempt to invoke virtual method 'android.os.Handler android.app.FragmentHostCallback.getHandler()' on a null object reference")) {
                        throw e3;
                    }
                    return;
                }
            case 7:
                AnimationAnimationListenerC0063e animationAnimationListenerC0063e = (AnimationAnimationListenerC0063e) obj;
                animationAnimationListenerC0063e.b.endViewTransition(animationAnimationListenerC0063e.f1350c);
                animationAnimationListenerC0063e.f1351d.d();
                return;
            case 8:
                DialogInterfaceOnCancelListenerC0071m dialogInterfaceOnCancelListenerC0071m = (DialogInterfaceOnCancelListenerC0071m) obj;
                dialogInterfaceOnCancelListenerC0071m.f1364U.onDismiss(dialogInterfaceOnCancelListenerC0071m.f1372c0);
                return;
            case 9:
                ((androidx.fragment.app.G) obj).x(true);
                return;
            case 10:
                C0148s0 c0148s0 = (C0148s0) obj;
                c0148s0.f2788l = null;
                c0148s0.drawableStateChanged();
                return;
            case 11:
                SearchView$SearchAutoComplete searchView$SearchAutoComplete = (SearchView$SearchAutoComplete) obj;
                if (searchView$SearchAutoComplete.f) {
                    ((InputMethodManager) searchView$SearchAutoComplete.getContext().getSystemService("input_method")).showSoftInput(searchView$SearchAutoComplete, 0);
                    searchView$SearchAutoComplete.f = false;
                    return;
                }
                return;
            case 12:
                ActionMenuView actionMenuView = ((Toolbar) obj).f1093a;
                if (actionMenuView == null || (c0132k = actionMenuView.f1061t) == null) {
                    return;
                }
                c0132k.l();
                return;
            default:
                G0.g gVar = (G0.g) obj;
                gVar.f183c = false;
                BottomSheetBehavior bottomSheetBehavior = (BottomSheetBehavior) gVar.f185e;
                P.f fVar = bottomSheetBehavior.f1664M;
                if (fVar != null && fVar.f()) {
                    gVar.a(gVar.b);
                    return;
                } else {
                    if (bottomSheetBehavior.f1663L == 2) {
                        bottomSheetBehavior.C(gVar.b);
                        return;
                    }
                    return;
                }
        }
    }
}
