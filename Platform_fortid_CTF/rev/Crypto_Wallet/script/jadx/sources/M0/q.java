package M0;

import java.util.Iterator;
import java.util.NoSuchElementException;

/* JADX INFO: loaded from: classes.dex */
public final class q implements Iterator {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final /* synthetic */ int f507a;
    public int b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final Object f508c;

    public q(Object[] objArr) {
        this.f507a = 1;
        this.b = 0;
        this.f508c = objArr;
    }

    @Override // java.util.Iterator
    public final boolean hasNext() {
        switch (this.f507a) {
            case 0:
                return ((Iterator) this.f508c).hasNext();
            default:
                return this.b < ((Object[]) this.f508c).length;
        }
    }

    @Override // java.util.Iterator
    public final Object next() {
        switch (this.f507a) {
            case 0:
                int i2 = this.b;
                this.b = i2 + 1;
                if (i2 >= 0) {
                    return new o(i2, ((Iterator) this.f508c).next());
                }
                throw new ArithmeticException("Index overflow has happened.");
            default:
                int i3 = this.b;
                Object[] objArr = (Object[]) this.f508c;
                if (i3 != objArr.length) {
                    this.b = i3 + 1;
                    return objArr[i3];
                }
                throw new NoSuchElementException("Out of elements: " + this.b);
        }
    }

    @Override // java.util.Iterator
    public final void remove() {
        switch (this.f507a) {
            case 0:
                throw new UnsupportedOperationException("Operation is not supported for read-only collection");
            default:
                throw new UnsupportedOperationException("Cannot remove element from an Array.");
        }
    }

    public q(Iterator it) {
        this.f507a = 0;
        T0.c.e(it, "iterator");
        this.f508c = it;
    }
}
