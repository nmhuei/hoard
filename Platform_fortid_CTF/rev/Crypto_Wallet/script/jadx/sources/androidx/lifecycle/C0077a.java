package androidx.lifecycle;

import java.lang.reflect.InvocationTargetException;
import java.lang.reflect.Method;
import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

/* JADX INFO: renamed from: androidx.lifecycle.a, reason: case insensitive filesystem */
/* JADX INFO: loaded from: classes.dex */
public final class C0077a {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final HashMap f1464a = new HashMap();
    public final HashMap b;

    public C0077a(HashMap map) {
        this.b = map;
        for (Map.Entry entry : map.entrySet()) {
            EnumC0088l enumC0088l = (EnumC0088l) entry.getValue();
            List arrayList = (List) this.f1464a.get(enumC0088l);
            if (arrayList == null) {
                arrayList = new ArrayList();
                this.f1464a.put(enumC0088l, arrayList);
            }
            arrayList.add((C0078b) entry.getKey());
        }
    }

    public static void a(List list, r rVar, EnumC0088l enumC0088l, q qVar) {
        if (list != null) {
            for (int size = list.size() - 1; size >= 0; size--) {
                C0078b c0078b = (C0078b) list.get(size);
                c0078b.getClass();
                try {
                    int i2 = c0078b.f1465a;
                    Method method = c0078b.b;
                    if (i2 == 0) {
                        method.invoke(qVar, null);
                    } else if (i2 == 1) {
                        method.invoke(qVar, rVar);
                    } else if (i2 == 2) {
                        method.invoke(qVar, rVar, enumC0088l);
                    }
                } catch (IllegalAccessException e2) {
                    throw new RuntimeException(e2);
                } catch (InvocationTargetException e3) {
                    throw new RuntimeException("Failed to call observer method", e3.getCause());
                }
            }
        }
    }
}
