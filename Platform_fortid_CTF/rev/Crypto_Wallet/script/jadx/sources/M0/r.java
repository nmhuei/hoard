package M0;

import java.util.ArrayList;
import java.util.Collections;
import java.util.Iterator;
import java.util.LinkedHashMap;
import java.util.Map;

/* JADX INFO: loaded from: classes.dex */
public abstract class r extends A.a {
    public static int A0(int i2) {
        if (i2 < 0) {
            return i2;
        }
        if (i2 < 3) {
            return i2 + 1;
        }
        if (i2 < 1073741824) {
            return (int) ((i2 / 0.75f) + 1.0f);
        }
        return Integer.MAX_VALUE;
    }

    public static Map B0(ArrayList arrayList) {
        m mVar = m.g;
        int size = arrayList.size();
        if (size == 0) {
            return mVar;
        }
        if (size == 1) {
            L0.a aVar = (L0.a) arrayList.get(0);
            T0.c.e(aVar, "pair");
            Map mapSingletonMap = Collections.singletonMap(aVar.g, aVar.f495h);
            T0.c.d(mapSingletonMap, "singletonMap(...)");
            return mapSingletonMap;
        }
        LinkedHashMap linkedHashMap = new LinkedHashMap(A0(arrayList.size()));
        Iterator it = arrayList.iterator();
        while (it.hasNext()) {
            L0.a aVar2 = (L0.a) it.next();
            linkedHashMap.put(aVar2.g, aVar2.f495h);
        }
        return linkedHashMap;
    }
}
