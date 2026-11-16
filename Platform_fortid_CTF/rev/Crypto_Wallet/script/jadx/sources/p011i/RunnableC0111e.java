package p011i;

import C.g;

/* JADX INFO: renamed from: i.e, reason: case insensitive filesystem */
/* JADX INFO: loaded from: classes.dex */
public final class RunnableC0111e implements Runnable {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final /* synthetic */ f f2472a;
    public final /* synthetic */ o b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final /* synthetic */ m f2473c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public final /* synthetic */ g f2474d;

    public RunnableC0111e(g gVar, f fVar, o oVar, m mVar) {
        this.f2474d = gVar;
        this.f2472a = fVar;
        this.b = oVar;
        this.f2473c = mVar;
    }

    @Override // java.lang.Runnable
    public final void run() {
        f fVar = this.f2472a;
        if (fVar != null) {
            g gVar = this.f2474d;
            ((g) gVar.b).f2498z = true;
            fVar.b.c(false);
            ((g) gVar.b).f2498z = false;
        }
        o oVar = this.b;
        if (oVar.isEnabled() && oVar.hasSubMenu()) {
            this.f2473c.q(oVar, null, 4);
        }
    }
}
