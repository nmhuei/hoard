package Z;

import android.view.View;

/* JADX INFO: renamed from: Z.t, reason: case insensitive filesystem */
/* JADX INFO: loaded from: classes.dex */
public final class C0052t {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public AbstractC0058z f841a;
    public int b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public int f842c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public boolean f843d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public boolean f844e;

    public C0052t() {
        d();
    }

    public final void a() {
        this.f842c = this.f843d ? this.f841a.g() : this.f841a.k();
    }

    public final void b(View view, int i2) {
        if (this.f843d) {
            this.f842c = this.f841a.m() + this.f841a.b(view);
        } else {
            this.f842c = this.f841a.e(view);
        }
        this.b = i2;
    }

    public final void c(View view, int i2) {
        int iM = this.f841a.m();
        if (iM >= 0) {
            b(view, i2);
            return;
        }
        this.b = i2;
        if (!this.f843d) {
            int iE = this.f841a.e(view);
            int iK = iE - this.f841a.k();
            this.f842c = iE;
            if (iK > 0) {
                int iG = (this.f841a.g() - Math.min(0, (this.f841a.g() - iM) - this.f841a.b(view))) - (this.f841a.c(view) + iE);
                if (iG < 0) {
                    this.f842c -= Math.min(iK, -iG);
                    return;
                }
                return;
            }
            return;
        }
        int iG2 = (this.f841a.g() - iM) - this.f841a.b(view);
        this.f842c = this.f841a.g() - iG2;
        if (iG2 > 0) {
            int iC = this.f842c - this.f841a.c(view);
            int iK2 = this.f841a.k();
            int iMin = iC - (Math.min(this.f841a.e(view) - iK2, 0) + iK2);
            if (iMin < 0) {
                this.f842c = Math.min(iG2, -iMin) + this.f842c;
            }
        }
    }

    public final void d() {
        this.b = -1;
        this.f842c = Integer.MIN_VALUE;
        this.f843d = false;
        this.f844e = false;
    }

    public final String toString() {
        return "AnchorInfo{mPosition=" + this.b + ", mCoordinate=" + this.f842c + ", mLayoutFromEnd=" + this.f843d + ", mValid=" + this.f844e + '}';
    }
}
