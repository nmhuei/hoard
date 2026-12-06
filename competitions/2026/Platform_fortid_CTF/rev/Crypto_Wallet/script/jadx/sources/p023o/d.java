package p023o;

import T0.c;
import java.util.Iterator;
import java.util.Map;
import java.util.NoSuchElementException;

/* JADX INFO: loaded from: classes.dex */
public final class d implements Iterator, Map.Entry {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public int f2905a;
    public int b = -1;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public boolean f2906c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public final /* synthetic */ f f2907d;

    public d(f fVar) {
        this.f2907d = fVar;
        this.f2905a = fVar.f2918i - 1;
    }

    @Override // java.util.Map.Entry
    public final boolean equals(Object obj) {
        if (!this.f2906c) {
            throw new IllegalStateException("This container does not support retaining Map.Entry objects");
        }
        if (!(obj instanceof Map.Entry)) {
            return false;
        }
        Map.Entry entry = (Map.Entry) obj;
        Object key = entry.getKey();
        int i2 = this.b;
        f fVar = this.f2907d;
        return c.a(key, fVar.f(i2)) && c.a(entry.getValue(), fVar.i(this.b));
    }

    @Override // java.util.Map.Entry
    public final Object getKey() {
        if (this.f2906c) {
            return this.f2907d.f(this.b);
        }
        throw new IllegalStateException("This container does not support retaining Map.Entry objects");
    }

    @Override // java.util.Map.Entry
    public final Object getValue() {
        if (this.f2906c) {
            return this.f2907d.i(this.b);
        }
        throw new IllegalStateException("This container does not support retaining Map.Entry objects");
    }

    @Override // java.util.Iterator
    public final boolean hasNext() {
        return this.b < this.f2905a;
    }

    @Override // java.util.Map.Entry
    public final int hashCode() {
        if (!this.f2906c) {
            throw new IllegalStateException("This container does not support retaining Map.Entry objects");
        }
        int i2 = this.b;
        f fVar = this.f2907d;
        Object objF = fVar.f(i2);
        Object objI = fVar.i(this.b);
        return (objF == null ? 0 : objF.hashCode()) ^ (objI != null ? objI.hashCode() : 0);
    }

    @Override // java.util.Iterator
    public final Object next() {
        if (!hasNext()) {
            throw new NoSuchElementException();
        }
        this.b++;
        this.f2906c = true;
        return this;
    }

    @Override // java.util.Iterator
    public final void remove() {
        if (!this.f2906c) {
            throw new IllegalStateException();
        }
        this.f2907d.g(this.b);
        this.b--;
        this.f2905a--;
        this.f2906c = false;
    }

    @Override // java.util.Map.Entry
    public final Object setValue(Object obj) {
        if (this.f2906c) {
            return this.f2907d.h(this.b, obj);
        }
        throw new IllegalStateException("This container does not support retaining Map.Entry objects");
    }

    public final String toString() {
        return getKey() + "=" + getValue();
    }
}
