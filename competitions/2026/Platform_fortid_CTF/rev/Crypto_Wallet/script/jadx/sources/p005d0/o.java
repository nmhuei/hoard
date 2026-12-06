package p005d0;

import java.util.ArrayList;
import p023o.f;

/* JADX INFO: loaded from: classes.dex */
public final class o extends n {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final /* synthetic */ f f2065a;
    public final /* synthetic */ p b;

    public o(p pVar, f fVar) {
        this.b = pVar;
        this.f2065a = fVar;
    }

    @Override // p005d0.k
    public final void c(m mVar) {
        ((ArrayList) this.f2065a.get(this.b.b)).remove(mVar);
        mVar.x(this);
    }
}
