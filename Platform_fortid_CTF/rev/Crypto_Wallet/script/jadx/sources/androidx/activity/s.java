package androidx.activity;

import androidx.fragment.app.y;

/* JADX INFO: loaded from: classes.dex */
public final class s implements c {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final y f970a;
    public final /* synthetic */ u b;

    public s(u uVar, y yVar) {
        T0.c.e(yVar, "onBackPressedCallback");
        this.b = uVar;
        this.f970a = yVar;
    }

    @Override // androidx.activity.c
    public final void cancel() {
        u uVar = this.b;
        M0.a aVar = uVar.b;
        y yVar = this.f970a;
        aVar.remove(yVar);
        if (T0.c.a(uVar.f976c, yVar)) {
            yVar.getClass();
            uVar.f976c = null;
        }
        yVar.b.remove(this);
        t tVar = yVar.f1440c;
        if (tVar != null) {
            tVar.a();
        }
        yVar.f1440c = null;
    }
}
