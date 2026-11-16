package androidx.activity;

import androidx.fragment.app.y;
import androidx.lifecycle.EnumC0088l;

/* JADX INFO: loaded from: classes.dex */
final class OnBackPressedDispatcher$LifecycleOnBackPressedCancellable implements androidx.lifecycle.p, c {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final androidx.lifecycle.t f927a;
    public final y b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public s f928c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public final /* synthetic */ u f929d;

    public OnBackPressedDispatcher$LifecycleOnBackPressedCancellable(u uVar, androidx.lifecycle.t tVar, y yVar) {
        T0.c.e(yVar, "onBackPressedCallback");
        this.f929d = uVar;
        this.f927a = tVar;
        this.b = yVar;
        tVar.a(this);
    }

    @Override // androidx.lifecycle.p
    public final void b(androidx.lifecycle.r rVar, EnumC0088l enumC0088l) {
        if (enumC0088l != EnumC0088l.ON_START) {
            if (enumC0088l != EnumC0088l.ON_STOP) {
                if (enumC0088l == EnumC0088l.ON_DESTROY) {
                    cancel();
                    return;
                }
                return;
            } else {
                s sVar = this.f928c;
                if (sVar != null) {
                    sVar.cancel();
                    return;
                }
                return;
            }
        }
        u uVar = this.f929d;
        uVar.getClass();
        y yVar = this.b;
        T0.c.e(yVar, "onBackPressedCallback");
        uVar.b.addLast(yVar);
        s sVar2 = new s(uVar, yVar);
        yVar.b.add(sVar2);
        uVar.d();
        yVar.f1440c = new t(1, uVar);
        this.f928c = sVar2;
    }

    @Override // androidx.activity.c
    public final void cancel() {
        this.f927a.f(this);
        this.b.b.remove(this);
        s sVar = this.f928c;
        if (sVar != null) {
            sVar.cancel();
        }
        this.f928c = null;
    }
}
