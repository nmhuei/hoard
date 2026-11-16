package X0;

import java.util.Iterator;
import java.util.concurrent.atomic.AtomicReference;

/* JADX INFO: loaded from: classes.dex */
public final class a implements b {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final AtomicReference f641a;

    public a(Q0.b bVar) {
        this.f641a = new AtomicReference(bVar);
    }

    @Override // X0.b
    public final Iterator iterator() {
        b bVar = (b) this.f641a.getAndSet(null);
        if (bVar != null) {
            return bVar.iterator();
        }
        throw new IllegalStateException("This sequence can be consumed only once.");
    }
}
