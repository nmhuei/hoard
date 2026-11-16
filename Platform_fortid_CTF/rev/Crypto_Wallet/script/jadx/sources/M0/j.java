package M0;

import androidx.lifecycle.F;
import androidx.lifecycle.I;
import androidx.lifecycle.InterfaceC0084h;
import androidx.lifecycle.J;
import androidx.lifecycle.K;
import androidx.lifecycle.L;
import androidx.lifecycle.M;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.LinkedHashMap;

/* JADX INFO: loaded from: classes.dex */
public final class j extends T0.d implements S0.a {
    public final /* synthetic */ int g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public final /* synthetic */ Object f504h;

    public /* synthetic */ j(int i2, Object obj) {
        this.g = i2;
        this.f504h = obj;
    }

    @Override // S0.a
    public final Object a() {
        switch (this.g) {
            case 0:
                return ((ArrayList) this.f504h).iterator();
            default:
                M m2 = (M) this.f504h;
                ArrayList arrayList = new ArrayList();
                T0.f.f602a.getClass();
                Class clsA = new T0.b(I.class).a();
                T0.c.c(clsA, "null cannot be cast to non-null type java.lang.Class<T of kotlin.jvm.JvmClassMappingKt.<get-java>>");
                arrayList.add(new V.d(clsA));
                V.d[] dVarArr = (V.d[]) arrayList.toArray(new V.d[0]);
                V.d[] dVarArr2 = (V.d[]) Arrays.copyOf(dVarArr, dVarArr.length);
                T0.c.e(dVarArr2, "initializers");
                L lC = m2.c();
                V.b bVarA = m2 instanceof InterfaceC0084h ? ((InterfaceC0084h) m2).a() : V.a.b;
                T0.c.e(lC, "store");
                T0.c.e(bVarA, "defaultCreationExtras");
                LinkedHashMap linkedHashMap = lC.f1460a;
                J j2 = (J) linkedHashMap.get("androidx.lifecycle.internal.SavedStateHandlesVM");
                if (I.class.isInstance(j2)) {
                    T0.c.c(j2, "null cannot be cast to non-null type T of androidx.lifecycle.ViewModelProvider.get");
                } else {
                    V.c cVar = new V.c(bVarA);
                    cVar.f609a.put(K.b, "androidx.lifecycle.internal.SavedStateHandlesVM");
                    try {
                        J j3 = null;
                        for (V.d dVar : dVarArr2) {
                            if (dVar.f610a.equals(I.class)) {
                                j3 = (J) F.g.b(cVar);
                            }
                        }
                        if (j3 == null) {
                            throw new IllegalArgumentException("No initializer set for given class ".concat(I.class.getName()));
                        }
                        J j4 = (J) linkedHashMap.put("androidx.lifecycle.internal.SavedStateHandlesVM", j3);
                        if (j4 != null) {
                            j4.a();
                        }
                        j2 = j3;
                    } catch (AbstractMethodError unused) {
                        throw new UnsupportedOperationException("Factory.create(String) is unsupported.  This Factory requires `CreationExtras` to be passed into `create` method.");
                    }
                }
                return (I) j2;
        }
    }
}
