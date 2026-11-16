package androidx.emoji2.text;

import K.C0018j;
import android.os.Build;
import java.util.ArrayList;

/* JADX INFO: loaded from: classes.dex */
public final class e extends P.e {
    public final /* synthetic */ f g;

    public e(f fVar) {
        this.g = fVar;
    }

    @Override // P.e
    public final void F(Throwable th) {
        this.g.f1195a.d(th);
    }

    @Override // P.e
    public final void I(H0.n nVar) {
        f fVar = this.g;
        fVar.f1196c = nVar;
        H0.n nVar2 = fVar.f1196c;
        i iVar = fVar.f1195a;
        fVar.b = new C0018j(nVar2, iVar.g, iVar.f1204i, Build.VERSION.SDK_INT >= 34 ? m.a() : P.e.t());
        i iVar2 = fVar.f1195a;
        iVar2.getClass();
        ArrayList arrayList = new ArrayList();
        iVar2.f1199a.writeLock().lock();
        try {
            iVar2.f1200c = 1;
            arrayList.addAll(iVar2.b);
            iVar2.b.clear();
            iVar2.f1199a.writeLock().unlock();
            iVar2.f1201d.post(new H.b(arrayList, iVar2.f1200c, (Throwable) null));
        } catch (Throwable th) {
            iVar2.f1199a.writeLock().unlock();
            throw th;
        }
    }
}
