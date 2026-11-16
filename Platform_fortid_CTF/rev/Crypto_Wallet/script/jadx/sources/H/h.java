package H;

import java.util.ArrayList;

/* JADX INFO: loaded from: classes.dex */
public final class h implements J.a {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final /* synthetic */ int f201a;
    public final /* synthetic */ Object b;

    public /* synthetic */ h(int i2, Object obj) {
        this.f201a = i2;
        this.b = obj;
    }

    @Override // J.a
    public final void a(Object obj) {
        switch (this.f201a) {
            case 0:
                i iVar = (i) obj;
                if (iVar == null) {
                    iVar = new i(-3);
                }
                ((B.i) this.b).G(iVar);
                return;
            default:
                i iVar2 = (i) obj;
                synchronized (j.f204c) {
                    try {
                        p023o.j jVar = j.f205d;
                        ArrayList arrayList = (ArrayList) jVar.get((String) this.b);
                        if (arrayList == null) {
                            return;
                        }
                        jVar.remove((String) this.b);
                        for (int i2 = 0; i2 < arrayList.size(); i2++) {
                            ((J.a) arrayList.get(i2)).a(iVar2);
                        }
                        return;
                    } catch (Throwable th) {
                        throw th;
                    }
                }
        }
    }
}
