package androidx.lifecycle;

import android.os.Looper;
import java.lang.ref.WeakReference;
import java.lang.reflect.Constructor;
import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Map;
import java.util.concurrent.atomic.AtomicReference;

/* JADX INFO: loaded from: classes.dex */
public final class t {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final boolean f1477a;
    public p017l.a b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public EnumC0089m f1478c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public final WeakReference f1479d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public int f1480e;
    public boolean f;
    public boolean g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public final ArrayList f1481h;

    public t(r rVar) {
        new AtomicReference();
        this.f1477a = true;
        this.b = new p017l.a();
        this.f1478c = EnumC0089m.f1470h;
        this.f1481h = new ArrayList();
        this.f1479d = new WeakReference(rVar);
    }

    public final void a(q qVar) {
        p reflectiveGenericLifecycleObserver;
        r rVar;
        ArrayList arrayList = this.f1481h;
        Object obj = null;
        c("addObserver");
        EnumC0089m enumC0089m = this.f1478c;
        EnumC0089m enumC0089m2 = EnumC0089m.g;
        if (enumC0089m != enumC0089m2) {
            enumC0089m2 = EnumC0089m.f1470h;
        }
        s sVar = new s();
        HashMap map = u.f1482a;
        boolean z2 = qVar instanceof p;
        boolean z3 = qVar instanceof InterfaceC0080d;
        if (z2 && z3) {
            reflectiveGenericLifecycleObserver = new DefaultLifecycleObserverAdapter((InterfaceC0080d) qVar, (p) qVar);
        } else if (z3) {
            reflectiveGenericLifecycleObserver = new DefaultLifecycleObserverAdapter((InterfaceC0080d) qVar, null);
        } else if (z2) {
            reflectiveGenericLifecycleObserver = (p) qVar;
        } else {
            Class<?> cls = qVar.getClass();
            if (u.c(cls) == 2) {
                Object obj2 = u.b.get(cls);
                T0.c.b(obj2);
                List list = (List) obj2;
                if (list.size() == 1) {
                    u.a((Constructor) list.get(0), qVar);
                    throw null;
                }
                int size = list.size();
                InterfaceC0083g[] interfaceC0083gArr = new InterfaceC0083g[size];
                if (size > 0) {
                    u.a((Constructor) list.get(0), qVar);
                    throw null;
                }
                reflectiveGenericLifecycleObserver = new CompositeGeneratedAdaptersObserver(interfaceC0083gArr);
            } else {
                reflectiveGenericLifecycleObserver = new ReflectiveGenericLifecycleObserver(qVar);
            }
        }
        sVar.b = reflectiveGenericLifecycleObserver;
        sVar.f1476a = enumC0089m2;
        p017l.a aVar = this.b;
        p017l.c cVarA = aVar.a(qVar);
        if (cVarA != null) {
            obj = cVarA.b;
        } else {
            HashMap map2 = aVar.f2863k;
            p017l.c cVar = new p017l.c(qVar, sVar);
            aVar.f2873j++;
            p017l.c cVar2 = aVar.f2871h;
            if (cVar2 == null) {
                aVar.g = cVar;
                aVar.f2871h = cVar;
            } else {
                cVar2.f2867c = cVar;
                cVar.f2868d = cVar2;
                aVar.f2871h = cVar;
            }
            map2.put(qVar, cVar);
        }
        if (((s) obj) == null && (rVar = (r) this.f1479d.get()) != null) {
            boolean z4 = this.f1480e != 0 || this.f;
            EnumC0089m enumC0089mB = b(qVar);
            this.f1480e++;
            while (sVar.f1476a.compareTo(enumC0089mB) < 0 && this.b.f2863k.containsKey(qVar)) {
                arrayList.add(sVar.f1476a);
                C0086j c0086j = EnumC0088l.Companion;
                EnumC0089m enumC0089m3 = sVar.f1476a;
                c0086j.getClass();
                EnumC0088l enumC0088lA = C0086j.a(enumC0089m3);
                if (enumC0088lA == null) {
                    throw new IllegalStateException("no event up from " + sVar.f1476a);
                }
                sVar.a(rVar, enumC0088lA);
                arrayList.remove(arrayList.size() - 1);
                enumC0089mB = b(qVar);
            }
            if (!z4) {
                h();
            }
            this.f1480e--;
        }
    }

    public final EnumC0089m b(q qVar) {
        HashMap map = this.b.f2863k;
        p017l.c cVar = map.containsKey(qVar) ? ((p017l.c) map.get(qVar)).f2868d : null;
        EnumC0089m enumC0089m = cVar != null ? ((s) cVar.b).f1476a : null;
        ArrayList arrayList = this.f1481h;
        EnumC0089m enumC0089m2 = arrayList.isEmpty() ? null : (EnumC0089m) arrayList.get(arrayList.size() - 1);
        EnumC0089m enumC0089m3 = this.f1478c;
        T0.c.e(enumC0089m3, "state1");
        if (enumC0089m == null || enumC0089m.compareTo(enumC0089m3) >= 0) {
            enumC0089m = enumC0089m3;
        }
        return (enumC0089m2 == null || enumC0089m2.compareTo(enumC0089m) >= 0) ? enumC0089m : enumC0089m2;
    }

    public final void c(String str) {
        if (this.f1477a) {
            ((p015k.a) p015k.a.k().f2832a).getClass();
            if (Looper.getMainLooper().getThread() == Thread.currentThread()) {
                return;
            }
            throw new IllegalStateException(("Method " + str + " must be called on the main thread").toString());
        }
    }

    public final void d(EnumC0088l enumC0088l) {
        T0.c.e(enumC0088l, "event");
        c("handleLifecycleEvent");
        e(enumC0088l.a());
    }

    public final void e(EnumC0089m enumC0089m) {
        EnumC0089m enumC0089m2 = this.f1478c;
        if (enumC0089m2 == enumC0089m) {
            return;
        }
        EnumC0089m enumC0089m3 = EnumC0089m.f1470h;
        EnumC0089m enumC0089m4 = EnumC0089m.g;
        if (enumC0089m2 == enumC0089m3 && enumC0089m == enumC0089m4) {
            throw new IllegalStateException(("no event down from " + this.f1478c + " in component " + this.f1479d.get()).toString());
        }
        this.f1478c = enumC0089m;
        if (this.f || this.f1480e != 0) {
            this.g = true;
            return;
        }
        this.f = true;
        h();
        this.f = false;
        if (this.f1478c == enumC0089m4) {
            this.b = new p017l.a();
        }
    }

    public final void f(q qVar) {
        c("removeObserver");
        this.b.b(qVar);
    }

    public final void g() {
        EnumC0089m enumC0089m = EnumC0089m.f1471i;
        c("setCurrentState");
        e(enumC0089m);
    }

    public final void h() {
        EnumC0088l enumC0088l;
        r rVar = (r) this.f1479d.get();
        if (rVar == null) {
            throw new IllegalStateException("LifecycleOwner of this LifecycleRegistry is already garbage collected. It is too late to change lifecycle state.");
        }
        while (true) {
            p017l.a aVar = this.b;
            if (aVar.f2873j != 0) {
                p017l.c cVar = aVar.g;
                T0.c.b(cVar);
                EnumC0089m enumC0089m = ((s) cVar.b).f1476a;
                p017l.c cVar2 = this.b.f2871h;
                T0.c.b(cVar2);
                EnumC0089m enumC0089m2 = ((s) cVar2.b).f1476a;
                if (enumC0089m == enumC0089m2 && this.f1478c == enumC0089m2) {
                    break;
                }
                this.g = false;
                EnumC0089m enumC0089m3 = this.f1478c;
                p017l.c cVar3 = this.b.g;
                T0.c.b(cVar3);
                if (enumC0089m3.compareTo(((s) cVar3.b).f1476a) < 0) {
                    p017l.a aVar2 = this.b;
                    p017l.b bVar = new p017l.b(aVar2.f2871h, aVar2.g, 1);
                    aVar2.f2872i.put(bVar, Boolean.FALSE);
                    while (bVar.hasNext() && !this.g) {
                        Map.Entry entry = (Map.Entry) bVar.next();
                        T0.c.d(entry, "next()");
                        q qVar = (q) entry.getKey();
                        s sVar = (s) entry.getValue();
                        while (sVar.f1476a.compareTo(this.f1478c) > 0 && !this.g && this.b.f2863k.containsKey(qVar)) {
                            C0086j c0086j = EnumC0088l.Companion;
                            EnumC0089m enumC0089m4 = sVar.f1476a;
                            c0086j.getClass();
                            T0.c.e(enumC0089m4, "state");
                            int iOrdinal = enumC0089m4.ordinal();
                            if (iOrdinal == 2) {
                                enumC0088l = EnumC0088l.ON_DESTROY;
                            } else if (iOrdinal != 3) {
                                enumC0088l = iOrdinal != 4 ? null : EnumC0088l.ON_PAUSE;
                            } else {
                                enumC0088l = EnumC0088l.ON_STOP;
                            }
                            if (enumC0088l == null) {
                                throw new IllegalStateException("no event down from " + sVar.f1476a);
                            }
                            this.f1481h.add(enumC0088l.a());
                            sVar.a(rVar, enumC0088l);
                            ArrayList arrayList = this.f1481h;
                            arrayList.remove(arrayList.size() - 1);
                        }
                    }
                }
                p017l.c cVar4 = this.b.f2871h;
                if (!this.g && cVar4 != null && this.f1478c.compareTo(((s) cVar4.b).f1476a) > 0) {
                    p017l.a aVar3 = this.b;
                    aVar3.getClass();
                    p017l.d dVar = new p017l.d(aVar3);
                    aVar3.f2872i.put(dVar, Boolean.FALSE);
                    while (dVar.hasNext() && !this.g) {
                        Map.Entry entry2 = (Map.Entry) dVar.next();
                        q qVar2 = (q) entry2.getKey();
                        s sVar2 = (s) entry2.getValue();
                        while (sVar2.f1476a.compareTo(this.f1478c) < 0 && !this.g && this.b.f2863k.containsKey(qVar2)) {
                            this.f1481h.add(sVar2.f1476a);
                            C0086j c0086j2 = EnumC0088l.Companion;
                            EnumC0089m enumC0089m5 = sVar2.f1476a;
                            c0086j2.getClass();
                            EnumC0088l enumC0088lA = C0086j.a(enumC0089m5);
                            if (enumC0088lA == null) {
                                throw new IllegalStateException("no event up from " + sVar2.f1476a);
                            }
                            sVar2.a(rVar, enumC0088lA);
                            ArrayList arrayList2 = this.f1481h;
                            arrayList2.remove(arrayList2.size() - 1);
                        }
                    }
                }
            } else {
                break;
            }
        }
        this.g = false;
    }
}
