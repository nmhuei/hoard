package p036v;

import p032t.d;

/* JADX INFO: loaded from: classes.dex */
public final class a extends c {
    public int g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public int f3298h;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public p032t.a f3299i;

    @Override // p036v.c
    public final void f(d dVar, boolean z2) {
        int i2 = this.g;
        this.f3298h = i2;
        if (z2) {
            if (i2 == 5) {
                this.f3298h = 1;
            } else if (i2 == 6) {
                this.f3298h = 0;
            }
        } else if (i2 == 5) {
            this.f3298h = 0;
        } else if (i2 == 6) {
            this.f3298h = 1;
        }
        if (dVar instanceof p032t.a) {
            ((p032t.a) dVar).f3038f0 = this.f3298h;
        }
    }

    public int getMargin() {
        return this.f3299i.f3039h0;
    }

    public int getType() {
        return this.g;
    }

    public void setAllowsGoneWidget(boolean z2) {
        this.f3299i.g0 = z2;
    }

    public void setDpMargin(int i2) {
        this.f3299i.f3039h0 = (int) ((i2 * getResources().getDisplayMetrics().density) + 0.5f);
    }

    public void setMargin(int i2) {
        this.f3299i.f3039h0 = i2;
    }

    public void setType(int i2) {
        this.g = i2;
    }
}
