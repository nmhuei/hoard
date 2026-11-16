package p027q;

import p015k.c;

/* JADX INFO: loaded from: classes.dex */
public final class e extends c {
    @Override // p015k.c
    public final boolean a(g gVar, c cVar) {
        c cVar2 = c.b;
        synchronized (gVar) {
            try {
                if (gVar.b != cVar) {
                    return false;
                }
                gVar.b = cVar2;
                return true;
            } catch (Throwable th) {
                throw th;
            }
        }
    }

    @Override // p015k.c
    public final boolean b(g gVar, Object obj, Object obj2) {
        synchronized (gVar) {
            try {
                if (gVar.f2940a != obj) {
                    return false;
                }
                gVar.f2940a = obj2;
                return true;
            } catch (Throwable th) {
                throw th;
            }
        }
    }

    @Override // p015k.c
    public final boolean c(g gVar, f fVar, f fVar2) {
        synchronized (gVar) {
            try {
                if (gVar.f2941c != fVar) {
                    return false;
                }
                gVar.f2941c = fVar2;
                return true;
            } catch (Throwable th) {
                throw th;
            }
        }
    }

    @Override // p015k.c
    public final void i(f fVar, f fVar2) {
        fVar.b = fVar2;
    }

    @Override // p015k.c
    public final void j(f fVar, Thread thread) {
        fVar.f2937a = thread;
    }
}
