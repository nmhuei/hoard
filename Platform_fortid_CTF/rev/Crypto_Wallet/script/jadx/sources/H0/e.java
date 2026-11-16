package H0;

import K.InterfaceC0023o;
import K.h0;
import android.view.View;

/* JADX INFO: loaded from: classes.dex */
public final class e implements InterfaceC0023o {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final /* synthetic */ j f219a;

    public /* synthetic */ e(j jVar) {
        this.f219a = jVar;
    }

    public void a(View view) {
        if (view.getParent() != null) {
            view.setVisibility(8);
        }
        this.f219a.a(0);
    }

    @Override // K.InterfaceC0023o
    public h0 b(View view, h0 h0Var) {
        int iA = h0Var.a();
        j jVar = this.f219a;
        jVar.f246l = iA;
        jVar.f247m = h0Var.b();
        jVar.f248n = h0Var.c();
        jVar.e();
        return h0Var;
    }
}
