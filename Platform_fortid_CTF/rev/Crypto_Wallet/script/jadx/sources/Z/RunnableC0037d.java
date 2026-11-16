package Z;

import android.view.View;
import android.view.ViewPropertyAnimator;
import java.util.ArrayList;
import java.util.Iterator;

/* JADX INFO: renamed from: Z.d, reason: case insensitive filesystem */
/* JADX INFO: loaded from: classes.dex */
public final class RunnableC0037d implements Runnable {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final /* synthetic */ int f730a;
    public final /* synthetic */ ArrayList b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final /* synthetic */ C0043j f731c;

    public /* synthetic */ RunnableC0037d(C0043j c0043j, ArrayList arrayList, int i2) {
        this.f730a = i2;
        this.f731c = c0043j;
        this.b = arrayList;
    }

    @Override // java.lang.Runnable
    public final void run() {
        switch (this.f730a) {
            case 0:
                ArrayList arrayList = this.b;
                Iterator it = arrayList.iterator();
                while (true) {
                    boolean zHasNext = it.hasNext();
                    C0043j c0043j = this.f731c;
                    if (!zHasNext) {
                        arrayList.clear();
                        c0043j.f780m.remove(arrayList);
                    } else {
                        C0042i c0042i = (C0042i) it.next();
                        a0 a0Var = c0042i.f766a;
                        c0043j.getClass();
                        View view = a0Var.f706a;
                        int i2 = c0042i.f768d - c0042i.b;
                        int i3 = c0042i.f769e - c0042i.f767c;
                        if (i2 != 0) {
                            view.animate().translationX(0.0f);
                        }
                        if (i3 != 0) {
                            view.animate().translationY(0.0f);
                        }
                        ViewPropertyAnimator viewPropertyAnimatorAnimate = view.animate();
                        c0043j.f783p.add(a0Var);
                        viewPropertyAnimatorAnimate.setDuration(c0043j.f654e).setListener(new C0039f(c0043j, a0Var, i2, view, i3, viewPropertyAnimatorAnimate)).start();
                    }
                    break;
                }
                break;
            case 1:
                ArrayList arrayList2 = this.b;
                Iterator it2 = arrayList2.iterator();
                while (true) {
                    boolean zHasNext2 = it2.hasNext();
                    C0043j c0043j2 = this.f731c;
                    if (!zHasNext2) {
                        arrayList2.clear();
                        c0043j2.f781n.remove(arrayList2);
                    } else {
                        C0041h c0041h = (C0041h) it2.next();
                        c0043j2.getClass();
                        a0 a0Var2 = c0041h.f753a;
                        View view2 = a0Var2 == null ? null : a0Var2.f706a;
                        a0 a0Var3 = c0041h.b;
                        View view3 = a0Var3 != null ? a0Var3.f706a : null;
                        ArrayList arrayList3 = c0043j2.f785r;
                        long j2 = c0043j2.f;
                        if (view2 != null) {
                            ViewPropertyAnimator duration = view2.animate().setDuration(j2);
                            arrayList3.add(c0041h.f753a);
                            duration.translationX(c0041h.f756e - c0041h.f754c);
                            duration.translationY(c0041h.f - c0041h.f755d);
                            duration.alpha(0.0f).setListener(new C0040g(c0043j2, c0041h, duration, view2, 0)).start();
                        }
                        if (view3 != null) {
                            ViewPropertyAnimator viewPropertyAnimatorAnimate2 = view3.animate();
                            arrayList3.add(c0041h.b);
                            viewPropertyAnimatorAnimate2.translationX(0.0f).translationY(0.0f).setDuration(j2).alpha(1.0f).setListener(new C0040g(c0043j2, c0041h, viewPropertyAnimatorAnimate2, view3, 1)).start();
                        }
                        it2 = it2;
                    }
                    break;
                }
                break;
            default:
                ArrayList arrayList4 = this.b;
                Iterator it3 = arrayList4.iterator();
                while (true) {
                    boolean zHasNext3 = it3.hasNext();
                    C0043j c0043j3 = this.f731c;
                    if (!zHasNext3) {
                        arrayList4.clear();
                        c0043j3.f779l.remove(arrayList4);
                    } else {
                        a0 a0Var4 = (a0) it3.next();
                        c0043j3.getClass();
                        View view4 = a0Var4.f706a;
                        ViewPropertyAnimator viewPropertyAnimatorAnimate3 = view4.animate();
                        c0043j3.f782o.add(a0Var4);
                        viewPropertyAnimatorAnimate3.alpha(1.0f).setDuration(c0043j3.f652c).setListener(new C0038e(c0043j3, a0Var4, view4, viewPropertyAnimatorAnimate3)).start();
                    }
                    break;
                }
                break;
        }
    }
}
