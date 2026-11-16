package p017l;

import java.util.Iterator;
import java.util.Map;
import java.util.WeakHashMap;

/* JADX INFO: loaded from: classes.dex */
public class f implements Iterable {
    public c g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public c f2871h;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public final WeakHashMap f2872i = new WeakHashMap();

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public int f2873j = 0;

    public c a(Object obj) {
        c cVar = this.g;
        while (cVar != null && !cVar.f2866a.equals(obj)) {
            cVar = cVar.f2867c;
        }
        return cVar;
    }

    public Object b(Object obj) {
        c cVarA = a(obj);
        if (cVarA == null) {
            return null;
        }
        this.f2873j--;
        WeakHashMap weakHashMap = this.f2872i;
        if (!weakHashMap.isEmpty()) {
            Iterator it = weakHashMap.keySet().iterator();
            while (it.hasNext()) {
                ((e) it.next()).a(cVarA);
            }
        }
        c cVar = cVarA.f2868d;
        if (cVar != null) {
            cVar.f2867c = cVarA.f2867c;
        } else {
            this.g = cVarA.f2867c;
        }
        c cVar2 = cVarA.f2867c;
        if (cVar2 != null) {
            cVar2.f2868d = cVar;
        } else {
            this.f2871h = cVar;
        }
        cVarA.f2867c = null;
        cVarA.f2868d = null;
        return cVarA.b;
    }

    public final boolean equals(Object obj) {
        b bVar;
        if (obj == this) {
            return true;
        }
        if (!(obj instanceof f)) {
            return false;
        }
        f fVar = (f) obj;
        if (this.f2873j != fVar.f2873j) {
            return false;
        }
        Iterator it = iterator();
        Iterator it2 = fVar.iterator();
        while (true) {
            bVar = (b) it;
            if (!bVar.hasNext()) {
                break;
            }
            b bVar2 = (b) it2;
            if (!bVar2.hasNext()) {
                break;
            }
            Map.Entry entry = (Map.Entry) bVar.next();
            Object next = bVar2.next();
            if ((entry == null && next != null) || (entry != null && !entry.equals(next))) {
                return false;
            }
        }
        return (bVar.hasNext() || ((b) it2).hasNext()) ? false : true;
    }

    public final int hashCode() {
        Iterator it = iterator();
        int iHashCode = 0;
        while (true) {
            b bVar = (b) it;
            if (!bVar.hasNext()) {
                return iHashCode;
            }
            iHashCode += ((Map.Entry) bVar.next()).hashCode();
        }
    }

    @Override // java.lang.Iterable
    public final Iterator iterator() {
        b bVar = new b(this.g, this.f2871h, 0);
        this.f2872i.put(bVar, Boolean.FALSE);
        return bVar;
    }

    public final String toString() {
        StringBuilder sb = new StringBuilder("[");
        Iterator it = iterator();
        while (true) {
            b bVar = (b) it;
            if (!bVar.hasNext()) {
                sb.append("]");
                return sb.toString();
            }
            sb.append(((Map.Entry) bVar.next()).toString());
            if (bVar.hasNext()) {
                sb.append(", ");
            }
        }
    }
}
