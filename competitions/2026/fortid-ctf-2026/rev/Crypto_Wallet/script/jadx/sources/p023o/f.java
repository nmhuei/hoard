package p023o;

import M0.b;
import java.util.Collection;
import java.util.Iterator;
import java.util.Map;
import java.util.Set;

/* JADX INFO: loaded from: classes.dex */
public final class f extends j implements Map {

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public a f2908j;

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public c f2909k;

    /* JADX INFO: renamed from: l, reason: collision with root package name */
    public e f2910l;

    /* JADX WARN: 'super' call moved to the top of the method (can break code semantics) */
    public f(j jVar) {
        super(0);
        int i2 = jVar.f2918i;
        b(this.f2918i + i2);
        if (this.f2918i != 0) {
            for (int i3 = 0; i3 < i2; i3++) {
                put(jVar.f(i3), jVar.i(i3));
            }
        } else if (i2 > 0) {
            b.A0(0, 0, i2, jVar.g, this.g);
            b.B0(jVar.f2917h, this.f2917h, 0, 0, i2 << 1);
            this.f2918i = i2;
        }
    }

    @Override // java.util.Map
    public final Set entrySet() {
        a aVar = this.f2908j;
        if (aVar != null) {
            return aVar;
        }
        a aVar2 = new a(this);
        this.f2908j = aVar2;
        return aVar2;
    }

    public final boolean j(Collection collection) {
        Iterator it = collection.iterator();
        while (it.hasNext()) {
            if (!super.containsKey(it.next())) {
                return false;
            }
        }
        return true;
    }

    public final boolean k(Collection collection) {
        int i2 = this.f2918i;
        Iterator it = collection.iterator();
        while (it.hasNext()) {
            super.remove(it.next());
        }
        return i2 != this.f2918i;
    }

    @Override // java.util.Map
    public final Set keySet() {
        c cVar = this.f2909k;
        if (cVar != null) {
            return cVar;
        }
        c cVar2 = new c(this);
        this.f2909k = cVar2;
        return cVar2;
    }

    @Override // java.util.Map
    public final void putAll(Map map) {
        b(map.size() + this.f2918i);
        for (Map.Entry entry : map.entrySet()) {
            put(entry.getKey(), entry.getValue());
        }
    }

    @Override // java.util.Map
    public final Collection values() {
        e eVar = this.f2910l;
        if (eVar != null) {
            return eVar;
        }
        e eVar2 = new e(this);
        this.f2910l = eVar2;
        return eVar2;
    }
}
