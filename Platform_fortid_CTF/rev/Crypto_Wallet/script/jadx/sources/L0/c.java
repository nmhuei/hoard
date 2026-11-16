package L0;

import M0.j;
import java.io.Serializable;

/* JADX INFO: loaded from: classes.dex */
public final class c implements Serializable {
    public j g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public volatile Object f496h = d.b;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public final Object f497i = this;

    public c(j jVar) {
        this.g = jVar;
    }

    public final Object a() {
        Object objA;
        Object obj = this.f496h;
        d dVar = d.b;
        if (obj != dVar) {
            return obj;
        }
        synchronized (this.f497i) {
            objA = this.f496h;
            if (objA == dVar) {
                j jVar = this.g;
                T0.c.b(jVar);
                objA = jVar.a();
                this.f496h = objA;
                this.g = null;
            }
        }
        return objA;
    }

    public final String toString() {
        return this.f496h != d.b ? String.valueOf(a()) : "Lazy value not initialized yet.";
    }
}
