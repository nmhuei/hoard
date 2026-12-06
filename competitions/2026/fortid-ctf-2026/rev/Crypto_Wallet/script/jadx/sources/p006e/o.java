package p006e;

import K.J;
import K.K;
import android.view.ViewGroup;

/* JADX INFO: loaded from: classes.dex */
public final class o implements Runnable {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final /* synthetic */ int f2167a;
    public final /* synthetic */ z b;

    public /* synthetic */ o(z zVar, int i2) {
        this.f2167a = i2;
        this.b = zVar;
    }

    @Override // java.lang.Runnable
    public final void run() {
        ViewGroup viewGroup;
        switch (this.f2167a) {
            case 0:
                z zVar = this.b;
                if ((zVar.f2219Z & 1) != 0) {
                    zVar.u(0);
                }
                if ((zVar.f2219Z & 4096) != 0) {
                    zVar.u(108);
                }
                zVar.f2218Y = false;
                zVar.f2219Z = 0;
                break;
            default:
                z zVar2 = this.b;
                zVar2.f2239w.showAtLocation(zVar2.f2238v, 55, 0, 0);
                K k2 = zVar2.f2241y;
                if (k2 != null) {
                    k2.b();
                }
                if (!(zVar2.f2242z && (viewGroup = zVar2.f2195A) != null && viewGroup.isLaidOut())) {
                    zVar2.f2238v.setAlpha(1.0f);
                    zVar2.f2238v.setVisibility(0);
                } else {
                    zVar2.f2238v.setAlpha(0.0f);
                    K kA = J.a(zVar2.f2238v);
                    kA.a(1.0f);
                    zVar2.f2241y = kA;
                    kA.d(new q(0, this));
                }
                break;
        }
    }
}
