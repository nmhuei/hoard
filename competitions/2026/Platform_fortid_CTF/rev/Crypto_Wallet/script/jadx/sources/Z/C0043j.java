package Z;

import K.C0022n;
import android.animation.TimeInterpolator;
import android.animation.ValueAnimator;
import android.view.View;
import java.util.ArrayList;

/* JADX INFO: renamed from: Z.j, reason: case insensitive filesystem */
/* JADX INFO: loaded from: classes.dex */
public final class C0043j extends H {

    /* JADX INFO: renamed from: s, reason: collision with root package name */
    public static TimeInterpolator f774s;
    public boolean g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public ArrayList f775h;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public ArrayList f776i;

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public ArrayList f777j;

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public ArrayList f778k;

    /* JADX INFO: renamed from: l, reason: collision with root package name */
    public ArrayList f779l;

    /* JADX INFO: renamed from: m, reason: collision with root package name */
    public ArrayList f780m;

    /* JADX INFO: renamed from: n, reason: collision with root package name */
    public ArrayList f781n;

    /* JADX INFO: renamed from: o, reason: collision with root package name */
    public ArrayList f782o;

    /* JADX INFO: renamed from: p, reason: collision with root package name */
    public ArrayList f783p;

    /* JADX INFO: renamed from: q, reason: collision with root package name */
    public ArrayList f784q;

    /* JADX INFO: renamed from: r, reason: collision with root package name */
    public ArrayList f785r;

    public static void h(ArrayList arrayList) {
        for (int size = arrayList.size() - 1; size >= 0; size--) {
            ((a0) arrayList.get(size)).f706a.animate().cancel();
        }
    }

    @Override // Z.H
    public final boolean a(a0 a0Var, a0 a0Var2, C0022n c0022n, C0022n c0022n2) {
        int i2;
        int i3;
        int i4 = c0022n.f467a;
        int i5 = c0022n.b;
        if (a0Var2.p()) {
            int i6 = c0022n.f467a;
            i3 = c0022n.b;
            i2 = i6;
        } else {
            i2 = c0022n2.f467a;
            i3 = c0022n2.b;
        }
        if (a0Var == a0Var2) {
            return g(a0Var, i4, i5, i2, i3);
        }
        View view = a0Var.f706a;
        float translationX = view.getTranslationX();
        float translationY = view.getTranslationY();
        float alpha = view.getAlpha();
        l(a0Var);
        view.setTranslationX(translationX);
        view.setTranslationY(translationY);
        view.setAlpha(alpha);
        l(a0Var2);
        float f = -((int) ((i2 - i4) - translationX));
        View view2 = a0Var2.f706a;
        view2.setTranslationX(f);
        view2.setTranslationY(-((int) ((i3 - i5) - translationY)));
        view2.setAlpha(0.0f);
        ArrayList arrayList = this.f778k;
        C0041h c0041h = new C0041h();
        c0041h.f753a = a0Var;
        c0041h.b = a0Var2;
        c0041h.f754c = i4;
        c0041h.f755d = i5;
        c0041h.f756e = i2;
        c0041h.f = i3;
        arrayList.add(c0041h);
        return true;
    }

    @Override // Z.H
    public final void d(a0 a0Var) {
        View view = a0Var.f706a;
        view.animate().cancel();
        ArrayList arrayList = this.f777j;
        int size = arrayList.size();
        while (true) {
            size--;
            if (size < 0) {
                break;
            }
            if (((C0042i) arrayList.get(size)).f766a == a0Var) {
                view.setTranslationY(0.0f);
                view.setTranslationX(0.0f);
                c(a0Var);
                arrayList.remove(size);
            }
        }
        j(this.f778k, a0Var);
        if (this.f775h.remove(a0Var)) {
            view.setAlpha(1.0f);
            c(a0Var);
        }
        if (this.f776i.remove(a0Var)) {
            view.setAlpha(1.0f);
            c(a0Var);
        }
        ArrayList arrayList2 = this.f781n;
        for (int size2 = arrayList2.size() - 1; size2 >= 0; size2--) {
            ArrayList arrayList3 = (ArrayList) arrayList2.get(size2);
            j(arrayList3, a0Var);
            if (arrayList3.isEmpty()) {
                arrayList2.remove(size2);
            }
        }
        ArrayList arrayList4 = this.f780m;
        for (int size3 = arrayList4.size() - 1; size3 >= 0; size3--) {
            ArrayList arrayList5 = (ArrayList) arrayList4.get(size3);
            for (int size4 = arrayList5.size() - 1; size4 >= 0; size4--) {
                if (((C0042i) arrayList5.get(size4)).f766a == a0Var) {
                    view.setTranslationY(0.0f);
                    view.setTranslationX(0.0f);
                    c(a0Var);
                    arrayList5.remove(size4);
                    if (!arrayList5.isEmpty()) {
                        break;
                    }
                    arrayList4.remove(size3);
                    break;
                }
            }
        }
        ArrayList arrayList6 = this.f779l;
        for (int size5 = arrayList6.size() - 1; size5 >= 0; size5--) {
            ArrayList arrayList7 = (ArrayList) arrayList6.get(size5);
            if (arrayList7.remove(a0Var)) {
                view.setAlpha(1.0f);
                c(a0Var);
                if (arrayList7.isEmpty()) {
                    arrayList6.remove(size5);
                }
            }
        }
        this.f784q.remove(a0Var);
        this.f782o.remove(a0Var);
        this.f785r.remove(a0Var);
        this.f783p.remove(a0Var);
        i();
    }

    @Override // Z.H
    public final void e() {
        ArrayList arrayList = this.f777j;
        int size = arrayList.size();
        while (true) {
            size--;
            if (size < 0) {
                break;
            }
            C0042i c0042i = (C0042i) arrayList.get(size);
            View view = c0042i.f766a.f706a;
            view.setTranslationY(0.0f);
            view.setTranslationX(0.0f);
            c(c0042i.f766a);
            arrayList.remove(size);
        }
        ArrayList arrayList2 = this.f775h;
        for (int size2 = arrayList2.size() - 1; size2 >= 0; size2--) {
            c((a0) arrayList2.get(size2));
            arrayList2.remove(size2);
        }
        ArrayList arrayList3 = this.f776i;
        int size3 = arrayList3.size();
        while (true) {
            size3--;
            if (size3 < 0) {
                break;
            }
            a0 a0Var = (a0) arrayList3.get(size3);
            a0Var.f706a.setAlpha(1.0f);
            c(a0Var);
            arrayList3.remove(size3);
        }
        ArrayList arrayList4 = this.f778k;
        for (int size4 = arrayList4.size() - 1; size4 >= 0; size4--) {
            C0041h c0041h = (C0041h) arrayList4.get(size4);
            a0 a0Var2 = c0041h.f753a;
            if (a0Var2 != null) {
                k(c0041h, a0Var2);
            }
            a0 a0Var3 = c0041h.b;
            if (a0Var3 != null) {
                k(c0041h, a0Var3);
            }
        }
        arrayList4.clear();
        if (f()) {
            ArrayList arrayList5 = this.f780m;
            for (int size5 = arrayList5.size() - 1; size5 >= 0; size5--) {
                ArrayList arrayList6 = (ArrayList) arrayList5.get(size5);
                for (int size6 = arrayList6.size() - 1; size6 >= 0; size6--) {
                    C0042i c0042i2 = (C0042i) arrayList6.get(size6);
                    View view2 = c0042i2.f766a.f706a;
                    view2.setTranslationY(0.0f);
                    view2.setTranslationX(0.0f);
                    c(c0042i2.f766a);
                    arrayList6.remove(size6);
                    if (arrayList6.isEmpty()) {
                        arrayList5.remove(arrayList6);
                    }
                }
            }
            ArrayList arrayList7 = this.f779l;
            for (int size7 = arrayList7.size() - 1; size7 >= 0; size7--) {
                ArrayList arrayList8 = (ArrayList) arrayList7.get(size7);
                for (int size8 = arrayList8.size() - 1; size8 >= 0; size8--) {
                    a0 a0Var4 = (a0) arrayList8.get(size8);
                    a0Var4.f706a.setAlpha(1.0f);
                    c(a0Var4);
                    arrayList8.remove(size8);
                    if (arrayList8.isEmpty()) {
                        arrayList7.remove(arrayList8);
                    }
                }
            }
            ArrayList arrayList9 = this.f781n;
            for (int size9 = arrayList9.size() - 1; size9 >= 0; size9--) {
                ArrayList arrayList10 = (ArrayList) arrayList9.get(size9);
                for (int size10 = arrayList10.size() - 1; size10 >= 0; size10--) {
                    C0041h c0041h2 = (C0041h) arrayList10.get(size10);
                    a0 a0Var5 = c0041h2.f753a;
                    if (a0Var5 != null) {
                        k(c0041h2, a0Var5);
                    }
                    a0 a0Var6 = c0041h2.b;
                    if (a0Var6 != null) {
                        k(c0041h2, a0Var6);
                    }
                    if (arrayList10.isEmpty()) {
                        arrayList9.remove(arrayList10);
                    }
                }
            }
            h(this.f784q);
            h(this.f783p);
            h(this.f782o);
            h(this.f785r);
            ArrayList arrayList11 = this.b;
            if (arrayList11.size() > 0) {
                arrayList11.get(0).getClass();
                throw new ClassCastException();
            }
            arrayList11.clear();
        }
    }

    @Override // Z.H
    public final boolean f() {
        return (this.f776i.isEmpty() && this.f778k.isEmpty() && this.f777j.isEmpty() && this.f775h.isEmpty() && this.f783p.isEmpty() && this.f784q.isEmpty() && this.f782o.isEmpty() && this.f785r.isEmpty() && this.f780m.isEmpty() && this.f779l.isEmpty() && this.f781n.isEmpty()) ? false : true;
    }

    public final boolean g(a0 a0Var, int i2, int i3, int i4, int i5) {
        View view = a0Var.f706a;
        int translationX = i2 + ((int) view.getTranslationX());
        int translationY = i3 + ((int) a0Var.f706a.getTranslationY());
        l(a0Var);
        int i6 = i4 - translationX;
        int i7 = i5 - translationY;
        if (i6 == 0 && i7 == 0) {
            c(a0Var);
            return false;
        }
        if (i6 != 0) {
            view.setTranslationX(-i6);
        }
        if (i7 != 0) {
            view.setTranslationY(-i7);
        }
        ArrayList arrayList = this.f777j;
        C0042i c0042i = new C0042i();
        c0042i.f766a = a0Var;
        c0042i.b = translationX;
        c0042i.f767c = translationY;
        c0042i.f768d = i4;
        c0042i.f769e = i5;
        arrayList.add(c0042i);
        return true;
    }

    public final void i() {
        if (f()) {
            return;
        }
        ArrayList arrayList = this.b;
        if (arrayList.size() <= 0) {
            arrayList.clear();
        } else {
            arrayList.get(0).getClass();
            throw new ClassCastException();
        }
    }

    public final void j(ArrayList arrayList, a0 a0Var) {
        for (int size = arrayList.size() - 1; size >= 0; size--) {
            C0041h c0041h = (C0041h) arrayList.get(size);
            if (k(c0041h, a0Var) && c0041h.f753a == null && c0041h.b == null) {
                arrayList.remove(c0041h);
            }
        }
    }

    public final boolean k(C0041h c0041h, a0 a0Var) {
        if (c0041h.b == a0Var) {
            c0041h.b = null;
        } else {
            if (c0041h.f753a != a0Var) {
                return false;
            }
            c0041h.f753a = null;
        }
        a0Var.f706a.setAlpha(1.0f);
        View view = a0Var.f706a;
        view.setTranslationX(0.0f);
        view.setTranslationY(0.0f);
        c(a0Var);
        return true;
    }

    public final void l(a0 a0Var) {
        if (f774s == null) {
            f774s = new ValueAnimator().getInterpolator();
        }
        a0Var.f706a.animate().setInterpolator(f774s);
        d(a0Var);
    }
}
