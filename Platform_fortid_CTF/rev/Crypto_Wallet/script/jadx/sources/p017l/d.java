package p017l;

import java.util.Iterator;

/* JADX INFO: loaded from: classes.dex */
public final class d extends e implements Iterator {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public c f2869a;
    public boolean b = true;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final /* synthetic */ f f2870c;

    public d(f fVar) {
        this.f2870c = fVar;
    }

    @Override // p017l.e
    public final void a(c cVar) {
        c cVar2 = this.f2869a;
        if (cVar == cVar2) {
            c cVar3 = cVar2.f2868d;
            this.f2869a = cVar3;
            this.b = cVar3 == null;
        }
    }

    @Override // java.util.Iterator
    public final boolean hasNext() {
        if (this.b) {
            return this.f2870c.g != null;
        }
        c cVar = this.f2869a;
        return (cVar == null || cVar.f2867c == null) ? false : true;
    }

    @Override // java.util.Iterator
    public final Object next() {
        if (this.b) {
            this.b = false;
            this.f2869a = this.f2870c.g;
        } else {
            c cVar = this.f2869a;
            this.f2869a = cVar != null ? cVar.f2867c : null;
        }
        return this.f2869a;
    }
}
