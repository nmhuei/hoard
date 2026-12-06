package p017l;

import java.util.HashMap;

/* JADX INFO: loaded from: classes.dex */
public final class a extends f {

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public final HashMap f2863k = new HashMap();

    @Override // p017l.f
    public final c a(Object obj) {
        return (c) this.f2863k.get(obj);
    }

    @Override // p017l.f
    public final Object b(Object obj) {
        Object objB = super.b(obj);
        this.f2863k.remove(obj);
        return objB;
    }
}
