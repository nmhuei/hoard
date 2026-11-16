package androidx.lifecycle;

import java.util.HashMap;
import java.util.List;

/* JADX INFO: loaded from: classes.dex */
@Deprecated
class ReflectiveGenericLifecycleObserver implements p {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final q f1461a;
    public final C0077a b;

    public ReflectiveGenericLifecycleObserver(q qVar) {
        this.f1461a = qVar;
        C0079c c0079c = C0079c.f1466c;
        Class<?> cls = qVar.getClass();
        C0077a c0077a = (C0077a) c0079c.f1467a.get(cls);
        this.b = c0077a == null ? c0079c.a(cls, null) : c0077a;
    }

    @Override // androidx.lifecycle.p
    public final void b(r rVar, EnumC0088l enumC0088l) {
        HashMap map = this.b.f1464a;
        List list = (List) map.get(enumC0088l);
        q qVar = this.f1461a;
        C0077a.a(list, rVar, enumC0088l, qVar);
        C0077a.a((List) map.get(EnumC0088l.ON_ANY), rVar, enumC0088l, qVar);
    }
}
