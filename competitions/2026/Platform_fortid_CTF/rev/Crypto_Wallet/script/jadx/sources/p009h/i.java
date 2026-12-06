package p009h;

import A.a;
import p013j.d1;

/* JADX INFO: loaded from: classes.dex */
public final class i extends a {

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public final /* synthetic */ int f2422e;
    public boolean f;
    public int g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public final /* synthetic */ Object f2423h;

    public i(j jVar) {
        this.f2422e = 0;
        this.f2423h = jVar;
        this.f = false;
        this.g = 0;
    }

    @Override // K.L
    public final void a() {
        switch (this.f2422e) {
            case 0:
                int i2 = this.g + 1;
                this.g = i2;
                j jVar = (j) this.f2423h;
                if (i2 == jVar.f2424a.size()) {
                    a aVar = jVar.f2426d;
                    if (aVar != null) {
                        aVar.a();
                    }
                    this.g = 0;
                    this.f = false;
                    jVar.f2427e = false;
                }
                break;
            default:
                if (!this.f) {
                    ((d1) this.f2423h).f2703a.setVisibility(this.g);
                }
                break;
        }
    }

    @Override // A.a, K.L
    public void b() {
        switch (this.f2422e) {
            case 1:
                this.f = true;
                break;
        }
    }

    @Override // A.a, K.L
    public final void c() {
        switch (this.f2422e) {
            case 0:
                if (!this.f) {
                    this.f = true;
                    a aVar = ((j) this.f2423h).f2426d;
                    if (aVar != null) {
                        aVar.c();
                    }
                    break;
                }
                break;
            default:
                ((d1) this.f2423h).f2703a.setVisibility(0);
                break;
        }
    }

    public i(d1 d1Var, int i2) {
        this.f2422e = 1;
        this.f2423h = d1Var;
        this.g = i2;
        this.f = false;
    }
}
