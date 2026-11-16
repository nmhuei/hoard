package p005d0;

import H0.n;
import P.e;
import android.animation.TimeInterpolator;
import android.view.ViewGroup;
import android.widget.FrameLayout;
import java.util.ArrayList;
import java.util.Iterator;

/* JADX INFO: renamed from: d0.a, reason: case insensitive filesystem */
/* JADX INFO: loaded from: classes.dex */
public final class C0090a extends m {

    /* JADX INFO: renamed from: A, reason: collision with root package name */
    public ArrayList f2015A;

    /* JADX INFO: renamed from: B, reason: collision with root package name */
    public boolean f2016B;

    /* JADX INFO: renamed from: C, reason: collision with root package name */
    public int f2017C;

    /* JADX INFO: renamed from: D, reason: collision with root package name */
    public boolean f2018D;

    /* JADX INFO: renamed from: E, reason: collision with root package name */
    public int f2019E;

    @Override // p005d0.m
    public final void A(long j2) {
        ArrayList arrayList;
        this.f2047c = j2;
        if (j2 < 0 || (arrayList = this.f2015A) == null) {
            return;
        }
        int size = arrayList.size();
        for (int i2 = 0; i2 < size; i2++) {
            ((m) this.f2015A.get(i2)).A(j2);
        }
    }

    @Override // p005d0.m
    public final void B(e eVar) {
        this.f2019E |= 8;
        int size = this.f2015A.size();
        for (int i2 = 0; i2 < size; i2++) {
            ((m) this.f2015A.get(i2)).B(eVar);
        }
    }

    @Override // p005d0.m
    public final void C(TimeInterpolator timeInterpolator) {
        this.f2019E |= 1;
        ArrayList arrayList = this.f2015A;
        if (arrayList != null) {
            int size = arrayList.size();
            for (int i2 = 0; i2 < size; i2++) {
                ((m) this.f2015A.get(i2)).C(timeInterpolator);
            }
        }
        this.f2048d = timeInterpolator;
    }

    @Override // p005d0.m
    public final void D(F0.e eVar) {
        super.D(eVar);
        this.f2019E |= 4;
        if (this.f2015A != null) {
            for (int i2 = 0; i2 < this.f2015A.size(); i2++) {
                ((m) this.f2015A.get(i2)).D(eVar);
            }
        }
    }

    @Override // p005d0.m
    public final void E() {
        this.f2019E |= 2;
        int size = this.f2015A.size();
        for (int i2 = 0; i2 < size; i2++) {
            ((m) this.f2015A.get(i2)).E();
        }
    }

    @Override // p005d0.m
    public final void F(long j2) {
        this.b = j2;
    }

    @Override // p005d0.m
    public final String H(String str) {
        String strH = super.H(str);
        for (int i2 = 0; i2 < this.f2015A.size(); i2++) {
            StringBuilder sb = new StringBuilder();
            sb.append(strH);
            sb.append("\n");
            sb.append(((m) this.f2015A.get(i2)).H(str + "  "));
            strH = sb.toString();
        }
        return strH;
    }

    public final void I(m mVar) {
        this.f2015A.add(mVar);
        mVar.f2051i = this;
        long j2 = this.f2047c;
        if (j2 >= 0) {
            mVar.A(j2);
        }
        if ((this.f2019E & 1) != 0) {
            mVar.C(this.f2048d);
        }
        if ((this.f2019E & 2) != 0) {
            mVar.E();
        }
        if ((this.f2019E & 4) != 0) {
            mVar.D(this.f2064v);
        }
        if ((this.f2019E & 8) != 0) {
            mVar.B(null);
        }
    }

    @Override // p005d0.m
    public final void c() {
        super.c();
        int size = this.f2015A.size();
        for (int i2 = 0; i2 < size; i2++) {
            ((m) this.f2015A.get(i2)).c();
        }
    }

    @Override // p005d0.m
    public final void d(u uVar) {
        if (t(uVar.b)) {
            for (m mVar : this.f2015A) {
                if (mVar.t(uVar.b)) {
                    mVar.d(uVar);
                    uVar.f2072c.add(mVar);
                }
            }
        }
    }

    @Override // p005d0.m
    public final void f(u uVar) {
        int size = this.f2015A.size();
        for (int i2 = 0; i2 < size; i2++) {
            ((m) this.f2015A.get(i2)).f(uVar);
        }
    }

    @Override // p005d0.m
    public final void g(u uVar) {
        if (t(uVar.b)) {
            for (m mVar : this.f2015A) {
                if (mVar.t(uVar.b)) {
                    mVar.g(uVar);
                    uVar.f2072c.add(mVar);
                }
            }
        }
    }

    @Override // p005d0.m
    /* JADX INFO: renamed from: j, reason: merged with bridge method [inline-methods] */
    public final m clone() {
        C0090a c0090a = (C0090a) super.clone();
        c0090a.f2015A = new ArrayList();
        int size = this.f2015A.size();
        for (int i2 = 0; i2 < size; i2++) {
            m mVarClone = ((m) this.f2015A.get(i2)).clone();
            c0090a.f2015A.add(mVarClone);
            mVarClone.f2051i = c0090a;
        }
        return c0090a;
    }

    @Override // p005d0.m
    public final void l(FrameLayout frameLayout, n nVar, n nVar2, ArrayList arrayList, ArrayList arrayList2) {
        long j2 = this.b;
        int size = this.f2015A.size();
        for (int i2 = 0; i2 < size; i2++) {
            m mVar = (m) this.f2015A.get(i2);
            if (j2 > 0 && (this.f2016B || i2 == 0)) {
                long j3 = mVar.b;
                if (j3 > 0) {
                    mVar.F(j3 + j2);
                } else {
                    mVar.F(j2);
                }
            }
            mVar.l(frameLayout, nVar, nVar2, arrayList, arrayList2);
        }
    }

    @Override // p005d0.m
    public final void w(ViewGroup viewGroup) {
        super.w(viewGroup);
        int size = this.f2015A.size();
        for (int i2 = 0; i2 < size; i2++) {
            ((m) this.f2015A.get(i2)).w(viewGroup);
        }
    }

    @Override // p005d0.m
    public final m x(k kVar) {
        super.x(kVar);
        return this;
    }

    @Override // p005d0.m
    public final void y(FrameLayout frameLayout) {
        super.y(frameLayout);
        int size = this.f2015A.size();
        for (int i2 = 0; i2 < size; i2++) {
            ((m) this.f2015A.get(i2)).y(frameLayout);
        }
    }

    @Override // p005d0.m
    public final void z() {
        if (this.f2015A.isEmpty()) {
            G();
            m();
            return;
        }
        r rVar = new r();
        rVar.b = this;
        Iterator it = this.f2015A.iterator();
        while (it.hasNext()) {
            ((m) it.next()).a(rVar);
        }
        this.f2017C = this.f2015A.size();
        if (this.f2016B) {
            Iterator it2 = this.f2015A.iterator();
            while (it2.hasNext()) {
                ((m) it2.next()).z();
            }
            return;
        }
        for (int i2 = 1; i2 < this.f2015A.size(); i2++) {
            ((m) this.f2015A.get(i2 - 1)).a(new r((m) this.f2015A.get(i2)));
        }
        m mVar = (m) this.f2015A.get(0);
        if (mVar != null) {
            mVar.z();
        }
    }
}
