package M0;

import java.util.ArrayList;
import java.util.Iterator;

/* JADX INFO: loaded from: classes.dex */
public final class p implements Iterable {
    public final j g;

    public p(j jVar) {
        this.g = jVar;
    }

    @Override // java.lang.Iterable
    public final Iterator iterator() {
        return new q(((ArrayList) this.g.f504h).iterator());
    }
}
